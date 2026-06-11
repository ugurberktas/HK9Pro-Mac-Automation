# WatchSploit: HK9 Pro+ macOS Interface CLI

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)](#)
[![Protocol](https://img.shields.io/badge/Protocol-BLE-orange.svg)](#)
[![Research](https://img.shields.io/badge/Research-Reverse%20Engineering-red.svg)](#)

A modular command-line utility to interface, reverse engineer, and automate tasks using the **HK9 Pro+** (Wearfit Pro firmware) smartwatch over Bluetooth Low Energy (BLE) on macOS.

---

## Features

- **Device Scanning**: Scan for nearby Bluetooth Low Energy devices with RSSI metrics.
- **GATT Attribute Discovery**: Explore services, characteristics, and handles present on the smartwatch.
- **macOS Lock Integration**: Automatically lock the macOS screen (using display sleep triggers) when the watch's charging sensor status changes. Highly resilient with background auto-reconnection.
- **Custom Notifications**: Craft and transmit protocol-compliant payloads to push custom notifications (e.g., spoofing WhatsApp icon popups) directly onto the watch.
- **Sequential Command Fuzzer**: Run command byte sweeps to discover undocumented smartwatch actions (vibration, screen awakenings, sensors, etc.).

---

## Installation

### Prerequisites

Ensure you have Python 3.8+ installed on macOS.

Install dependencies using `pip`:

```bash
pip install bleak
```

*Note: The tool uses macOS native corebluetooth libraries under the hood through `bleak` and does not require external drivers.*

---

## Configuration

Update `config.py` to change defaults, or override parameters dynamically using the CLI options:

- **MAC Address / UUID**: Watch identifier (get this by running the `scan` subcommand).
- **GATT UUIDs**: Notification and write characteristic UUIDs.
- **Triggers**: Hex payloads associated with charging/uncharging events.

---

## Usage

Run the tool using the clean subcommand CLI framework:

### 1. Scan for Watch Address
Find your watch's UUID or MAC address:
```bash
python3 main.py scan
```

### 2. Explore Watch Services
Inspect services and characteristics:
```bash
python3 main.py explore --address "6064AF3D-F2C7-6BA1-40BD-7F29C0B5B416"
```

### 3. Start macOS Locker Service
Monitor the watch's charger sensor in the background to lock the macOS screen immediately on plug/unplug:
```bash
python3 main.py lock --address "6064AF3D-F2C7-6BA1-40BD-7F29C0B5B416"
```

### 4. Push Custom Notification
Send a WhatsApp-style notification containing custom text:
```bash
python3 main.py notify "Hello from macOS!" --address "6064AF3D-F2C7-6BA1-40BD-7F29C0B5B416"
```

### 5. Fuzz Commands
Iterate through potential command bytes (`0x01` to `0x27`) to observe smartwatch side-effects:
```bash
python3 main.py fuzz --start 1 --end 40 --delay 0.5
```

---

## Disclaimer

> [!WARNING]
> This project is for educational and reverse-engineering research purposes only. The software is provided "as is", without warranty of any kind. The author is not responsible for any damage, loss of service, or security issues caused by interfacing with proprietary hardware.
