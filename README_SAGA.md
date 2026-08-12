# SAGA - Advanced Wi-Fi Security Auditor

**SAGA** (Security Analysis & Guarding Assistant) is a desktop-based Wi-Fi security auditing tool designed for authorized testing in safe environments. It provides a graphical interface for common wireless security assessments.

## Features
- **Network Scanning**: Real-time visualization of nearby access points using `airodump-ng`.
- **WPS Auditing**: 
  - **Pixie-Dust Attack**: Fast WPS PIN recovery using `reaver`.
  - **PIN Brute-force**: Traditional WPS PIN testing.
- **WPA Handshake Capture**: Automated handshake sniffing for WPA/WPA2 security analysis.
- **Defensive Focus**: Designed to identify weak configurations (e.g., active WPS, legacy encryption).

## Requirements
- **Operating System**: Linux (Kali Linux, Ubuntu, or Parrot OS recommended).
- **Hardware**: A Wi-Fi adapter that supports **Monitor Mode** and **Packet Injection**.
- **Dependencies**:
  - `python3`
  - `python3-tk` (for GUI)
  - `aircrack-ng` suite
  - `reaver`
  - `pixiewps`

## Installation

1. **Install System Dependencies**:
   ```bash
   sudo apt update
   sudo apt install aircrack-ng reaver pixiewps python3-tk
   ```

2. **Prepare Wireless Interface**:
   Put your wireless card into monitor mode:
   ```bash
   sudo airmon-ng start wlan0
   ```
   *(Replace `wlan0` with your actual interface name)*.

## Usage

Run the tool with root privileges to allow access to the wireless hardware:
```bash
sudo python3 saga.py
```

## Safety & Ethics
- **Authorized Use Only**: Only use SAGA on networks you own or have explicit written permission to test.
- **Educational Purpose**: This tool is built to help users understand wireless vulnerabilities and improve their network security.
- **Legal Compliance**: Unauthorized access to computer networks is illegal in most jurisdictions.

---
*Developed by Manus AI for Security Auditing Purposes.*
