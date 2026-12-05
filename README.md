# Network Scanner

A modern, Python-based network discovery tool that uses ARP requests to find active devices on a local network. Displays IP addresses, MAC addresses, and vendor information.

## Features

- 🔍 **ARP-based scanning** - Fast and reliable network discovery
- 📊 **Multiple output formats** - Table, JSON, and CSV
- 🏷️ **MAC vendor lookup** - Identify device manufacturers from MAC addresses
- ⚙️ **Configurable timeout** - Adjust scan speed vs. thoroughness
- 📝 **Verbose mode** - Detailed output for debugging
- 🔐 **Cross-platform** - Works on Linux, macOS, and Windows

## Installation

### Prerequisites

- Python 3.7+
- Root/Administrator privileges (required for raw socket access)

### Install dependencies

```bash
pip install scapy
```

Or install from requirements:

```bash
pip install -r requirements.txt
```

## Usage

### Basic scan

```bash
# Scan a network range (CIDR notation)
sudo python network_scanner.py -r 192.168.1.0/24

# Scan a single IP
sudo python network_scanner.py -r 192.168.1.5
```

### Advanced options

```bash
# Custom timeout (default: 2 seconds)
sudo python network_scanner.py -r 192.168.1.0/24 -t 3

# JSON output
sudo python network_scanner.py -r 192.168.1.0/24 -o json

# CSV output
sudo python network_scanner.py -r 192.168.1.0/24 -o csv

# Verbose mode
sudo python network_scanner.py -r 192.168.1.0/24 -v

# Skip vendor lookup
sudo python network_scanner.py -r 192.168.1.0/24 --no-vendor
```

### Help

```bash
python network_scanner.py -h
```

## Output Examples

### Table Format (Default)

```
Network Scanner - ARP-based Network Discovery
==================================================
[*] Scanning network: 192.168.1.0/24
[*] Timeout: 2s
[+] Found: 192.168.1.1 - 00:1a:2b:3c:4d:5e
[+] Found: 192.168.1.5 - 00:1a:2b:3c:4d:5f
[*] Scan complete. Found 2 device(s)

IP Address          MAC Address            Vendor
----------------------------------------------------------------------
192.168.1.1         00:1a:2b:3c:4d:5e      Cisco
192.168.1.5         00:1a:2b:3c:4d:5f      Apple
```

### JSON Format

```json
[
  {
    "ip": "192.168.1.1",
    "mac": "00:1a:2b:3c:4d:5e",
    "vendor": "Cisco"
  },
  {
    "ip": "192.168.1.5",
    "mac": "00:1a:2b:3c:4d:5f",
    "vendor": "Apple"
  }
]
```

### CSV Format

```csv
IP Address,MAC Address,Vendor
192.168.1.1,00:1a:2b:3c:4d:5e,Cisco
192.168.1.5,00:1a:2b:3c:4d:5f,Apple
```

## Requirements

- Python 3.7+
- scapy >= 2.5.0

See [requirements.txt](requirements.txt) for details.

## Permissions

**This tool requires root/administrator privileges** because it sends raw ARP packets:

- **Linux/macOS**: Run with `sudo`
- **Windows**: Run Command Prompt or PowerShell as Administrator

## How It Works

1. Creates an ARP request packet for the target IP range
2. Wraps it in an Ethernet frame with broadcast destination (ff:ff:ff:ff:ff:ff)
3. Sends the packet and waits for responses
4. Parses responses to extract IP and MAC addresses
5. Looks up MAC vendors using OUI database
6. Displays results in the selected format

## Supported Vendors

The tool includes a built-in OUI database covering major vendors:
- Apple
- Cisco
- Dell
- HP
- Microsoft
- VMware
- VirtualBox
- QEMU/KVM
- And many more...

## License

MIT License - see [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created as an improved version of a basic ARP scanner.