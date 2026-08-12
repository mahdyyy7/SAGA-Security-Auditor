import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import os
import re

class SAGATool:
    def __init__(self, root):
        self.root = root
        self.root.title("SAGA - Advanced Wi-Fi Security Auditor")
        self.root.geometry("900x600")
        self.root.configure(bg="#1e1e1e")

        self.setup_ui()
        self.process = None

    def setup_ui(self):
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#1e1e1e")
        style.configure("TLabel", background="#1e1e1e", foreground="#ffffff", font=("Helvetica", 10))
        style.configure("TButton", font=("Helvetica", 10, "bold"))
        
        # Header
        header = tk.Label(self.root, text="SAGA SECURITY AUDITOR", font=("Helvetica", 20, "bold"), bg="#1e1e1e", fg="#00ff00")
        header.pack(pady=10)

        # Main Container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Control Panel
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(side=tk.TOP, fill=tk.X, pady=5)

        ttk.Label(control_frame, text="Interface:").pack(side=tk.LEFT, padx=5)
        self.interface_entry = ttk.Entry(control_frame, width=15)
        self.interface_entry.insert(0, "wlan0")
        self.interface_entry.pack(side=tk.LEFT, padx=5)

        self.scan_btn = ttk.Button(control_frame, text="Scan Networks", command=self.start_scan)
        self.scan_btn.pack(side=tk.LEFT, padx=5)

        self.stop_btn = ttk.Button(control_frame, text="Stop", command=self.stop_process, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)

        # Tabs for different attacks
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=10)

        # Scan Tab
        self.scan_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.scan_tab, text="Network Scan")
        self.scan_output = scrolledtext.ScrolledText(self.scan_tab, bg="#000000", fg="#00ff00", font=("Courier", 10))
        self.scan_output.pack(fill=tk.BOTH, expand=True)

        # WPS Tab
        self.wps_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.wps_tab, text="WPS Audit")
        
        wps_ctrl = ttk.Frame(self.wps_tab)
        wps_ctrl.pack(fill=tk.X, pady=5)
        
        ttk.Label(wps_ctrl, text="BSSID:").pack(side=tk.LEFT, padx=5)
        self.bssid_entry = ttk.Entry(wps_ctrl, width=20)
        self.bssid_entry.pack(side=tk.LEFT, padx=5)
        
        self.pixie_btn = ttk.Button(wps_ctrl, text="Pixie-Dust Attack", command=lambda: self.start_wps("pixie"))
        self.pixie_btn.pack(side=tk.LEFT, padx=5)
        
        self.brute_btn = ttk.Button(wps_ctrl, text="Brute-Force PIN", command=lambda: self.start_wps("brute"))
        self.brute_btn.pack(side=tk.LEFT, padx=5)

        self.wps_output = scrolledtext.ScrolledText(self.wps_tab, bg="#000000", fg="#00ff00", font=("Courier", 10))
        self.wps_output.pack(fill=tk.BOTH, expand=True)

        # WPA Tab
        self.wpa_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.wpa_tab, text="WPA Handshake")
        
        wpa_ctrl = ttk.Frame(self.wpa_tab)
        wpa_ctrl.pack(fill=tk.X, pady=5)
        
        ttk.Label(wpa_ctrl, text="Target BSSID:").pack(side=tk.LEFT, padx=5)
        self.wpa_bssid = ttk.Entry(wpa_ctrl, width=20)
        self.wpa_bssid.pack(side=tk.LEFT, padx=5)
        
        self.capture_btn = ttk.Button(wpa_ctrl, text="Capture Handshake", command=self.start_handshake)
        self.capture_btn.pack(side=tk.LEFT, padx=5)

        self.wpa_output = scrolledtext.ScrolledText(self.wpa_tab, bg="#000000", fg="#00ff00", font=("Courier", 10))
        self.wpa_output.pack(fill=tk.BOTH, expand=True)

        # Status Bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = tk.Label(self.root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#333333", fg="#ffffff")
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def log(self, widget, message):
        widget.insert(tk.END, message + "\n")
        widget.see(tk.END)

    def run_command(self, cmd, widget):
        self.stop_btn.config(state=tk.NORMAL)
        try:
            self.process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, shell=True)
            for line in self.process.stdout:
                self.log(widget, line.strip())
            self.process.wait()
        except Exception as e:
            self.log(widget, f"Error: {str(e)}")
        finally:
            self.stop_btn.config(state=tk.DISABLED)
            self.status_var.set("Task Finished")

    def stop_process(self):
        if self.process:
            self.process.terminate()
            self.status_var.set("Process Terminated")

    def start_scan(self):
        iface = self.interface_entry.get()
        self.status_var.set(f"Scanning on {iface}...")
        self.scan_output.delete('1.0', tk.END)
        # Using airodump-ng for scanning
        cmd = f"sudo airodump-ng {iface}"
        threading.Thread(target=self.run_command, args=(cmd, self.scan_output), daemon=True).start()

    def start_wps(self, mode):
        iface = self.interface_entry.get()
        bssid = self.bssid_entry.get()
        if not bssid:
            messagebox.showerror("Error", "Please enter a BSSID")
            return
        
        self.wps_output.delete('1.0', tk.END)
        if mode == "pixie":
            self.status_var.set(f"Running Pixie-Dust on {bssid}...")
            cmd = f"sudo reaver -i {iface} -b {bssid} -K 1 -vv"
        else:
            self.status_var.set(f"Brute-forcing PIN on {bssid}...")
            cmd = f"sudo reaver -i {iface} -b {bssid} -vv"
        
        threading.Thread(target=self.run_command, args=(cmd, self.wps_output), daemon=True).start()

    def start_handshake(self):
        iface = self.interface_entry.get()
        bssid = self.wpa_bssid.get()
        if not bssid:
            messagebox.showerror("Error", "Please enter a BSSID")
            return
        
        self.wpa_output.delete('1.0', tk.END)
        self.status_var.set(f"Capturing handshake for {bssid}...")
        # Simplified handshake capture command
        cmd = f"sudo airodump-ng --bssid {bssid} -w capture {iface}"
        threading.Thread(target=self.run_command, args=(cmd, self.wpa_output), daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = SAGATool(root)
    root.mainloop()
