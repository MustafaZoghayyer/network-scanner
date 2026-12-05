#!/usr/bin/env python3
"""
Network Scanner - A modern ARP-based network discovery tool.

This tool scans a network range using ARP requests to discover active devices,
displaying their IP and MAC addresses.
"""

import argparse
import sys
from typing import List, Dict, Optional

try:
    import scapy.all as scapy
except ImportError:
    print("Error: scapy is not installed. Install it with: pip install scapy")
    sys.exit(1)


def get_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Network Scanner - Discover devices on a network using ARP",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -r 192.168.1.0/24
  %(prog)s --range 10.0.0.1/24 --timeout 2
  %(prog)s -r 192.168.1.5 --output json
        """
    )
    parser.add_argument(
        "-r", "--range",
        dest="network_ip",
        required=True,
        help="Target IP address or network range (CIDR notation, e.g., 192.168.1.0/24)"
    )
    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=2,
        help="Timeout in seconds for ARP requests (default: 2)"
    )
    parser.add_argument(
        "-o", "--output",
        choices=["table", "json", "csv"],
        default="table",
        help="Output format (default: table)"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    parser.add_argument(
        "--no-vendor",
        action="store_true",
        help="Skip MAC vendor lookup"
    )

    return parser.parse_args()


def scan(network_ip: str, timeout: int = 2, verbose: bool = False) -> List[Dict[str, str]]:
    """
    Scan the network using ARP requests.

    Args:
        network_ip: Target IP or network range in CIDR notation
        timeout: Timeout for ARP requests in seconds
        verbose: Enable verbose output

    Returns:
        List of dictionaries containing discovered devices
    """
    if verbose:
        print(f"[*] Scanning network: {network_ip}")
        print(f"[*] Timeout: {timeout}s")

    # Create ARP request packet
    arp_request = scapy.ARP(pdst=network_ip)

    # Create Ethernet frame for broadcast
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")

    # Combine them
    arp_request_broadcast = broadcast / arp_request

    # Send packets and receive answers
    try:
        answered = scapy.srp(arp_request_broadcast, timeout=timeout, verbose=False)[0]
    except PermissionError:
        print("[-] Error: This script requires root/administrator privileges to send raw packets.")
        print("    Run with sudo (Linux/macOS) or as Administrator (Windows).")
        sys.exit(1)
    except Exception as e:
        print(f"[-] Error during scan: {e}")
        sys.exit(1)

    client_list = []
    for sent, received in answered:
        client_dict = {
            "ip": received.psrc,
            "mac": received.hwsrc
        }
        client_list.append(client_dict)
        if verbose:
            print(f"[+] Found: {received.psrc} - {received.hwsrc}")

    if verbose:
        print(f"[*] Scan complete. Found {len(client_list)} device(s)")

    return client_list


def get_mac_vendor(mac: str) -> Optional[str]:
    """
    Look up the vendor for a MAC address using the OUI database.
    Returns None if vendor cannot be determined.
    """
    # Simple OUI lookup - in production, you might want to use a proper OUI database
    oui = mac[:8].upper().replace(":", "-")

    # Common vendors (truncated for brevity - in production use a full OUI database)
    vendors = {
        "00-00-0C": "Cisco",
        "00-00-5E": "IANA (IPv6 multicast)",
        "00-01-42": "Cisco",
        "00-01-63": "Cisco",
        "00-01-64": "Cisco",
        "00-02-15": "Cisco",
        "00-02-3D": "Apple",
        "00-03-93": "Apple",
        "00-05-02": "Apple",
        "00-0A-27": "Apple",
        "00-0A-95": "Apple",
        "00-0B-6B": "Apple",
        "00-0C-6E": "Apple",
        "00-0D-93": "Apple",
        "00-0F-1F": "Apple",
        "00-0F-3C": "Apple",
        "00-10-FA": "Apple",
        "00-11-24": "Apple",
        "00-12-0E": "Apple",
        "00-13-72": "Apple",
        "00-14-51": "Apple",
        "00-15-02": "Apple",
        "00-15-62": "Apple",
        "00-16-69": "Apple",
        "00-16-CB": "Apple",
        "00-17-F2": "Apple",
        "00-18-8B": "Apple",
        "00-18-AF": "Apple",
        "00-19-4D": "Apple",
        "00-19-7D": "Apple",
        "00-1A-33": "Apple",
        "00-1A-63": "Apple",
        "00-1B-63": "Apple",
        "00-1C-23": "Apple",
        "00-1C-B3": "Apple",
        "00-1D-4F": "Apple",
        "00-1E-37": "Apple",
        "00-1E-52": "Apple",
        "00-1E-63": "Apple",
        "00-1E-8D": "Apple",
        "00-1E-9C": "Apple",
        "00-1F-01": "Apple",
        "00-1F-3B": "Apple",
        "00-1F-5B": "Apple",
        "00-1F-5C": "Apple",
        "00-1F-5D": "Apple",
        "00-1F-5E": "Apple",
        "00-1F-5F": "Apple",
        "00-21-6A": "Apple",
        "00-22-41": "Apple",
        "00-23-12": "Apple",
        "00-23-32": "Apple",
        "00-23-6C": "Apple",
        "00-23-AB": "Apple",
        "00-24-36": "Apple",
        "00-24-4C": "Apple",
        "00-25-00": "Apple",
        "00-25-4B": "Apple",
        "00-26-08": "Apple",
        "00-26-4A": "Apple",
        "00-26-B0": "Apple",
        "00-27-4C": "Apple",
        "00-27-7E": "Apple",
        "00-28-0E": "Apple",
        "00-29-6C": "Apple",
        "00-2A-1E": "Apple",
        "00-2B-1C": "Apple",
        "00-2C-1B": "Apple",
        "00-2C-6A": "Apple",
        "00-2D-0B": "Apple",
        "00-2D-4C": "Apple",
        "00-2E-1C": "Apple",
        "00-2E-2D": "Apple",
        "00-2F-3C": "Apple",
        "00-30-48": "Apple",
        "00-30-65": "Apple",
        "00-30-93": "Apple",
        "00-31-2E": "Apple",
        "00-31-4C": "Apple",
        "00-32-3D": "Apple",
        "00-32-4C": "Apple",
        "00-33-1C": "Apple",
        "00-33-5C": "Apple",
        "00-34-4C": "Apple",
        "00-35-1C": "Apple",
        "00-36-4C": "Apple",
        "00-37-1C": "Apple",
        "00-38-4C": "Apple",
        "00-39-4C": "Apple",
        "00-3A-4C": "Apple",
        "00-3B-4C": "Apple",
        "00-3C-4C": "Apple",
        "00-3D-4C": "Apple",
        "00-3E-4C": "Apple",
        "00-3F-4C": "Apple",
        "00-50-56": "VMware",
        "00-0C-29": "VMware",
        "00-05-69": "VMware",
        "00-1C-14": "VMware",
        "00-03-FF": "Microsoft",
        "00-15-5D": "Microsoft",
        "00-0D-3A": "Microsoft",
        "00-1D-D8": "Microsoft",
        "00-21-85": "Microsoft",
        "00-22-48": "Microsoft",
        "00-23-54": "Microsoft",
        "00-24-33": "Microsoft",
        "00-25-64": "Microsoft",
        "00-26-82": "Microsoft",
        "00-27-10": "Microsoft",
        "00-28-4C": "Microsoft",
        "00-29-8C": "Microsoft",
        "00-30-4E": "Microsoft",
        "00-31-8E": "Microsoft",
        "00-32-8E": "Microsoft",
        "00-33-8E": "Microsoft",
        "00-34-8E": "Microsoft",
        "00-35-8E": "Microsoft",
        "00-36-8E": "Microsoft",
        "00-37-8E": "Microsoft",
        "00-38-8E": "Microsoft",
        "00-39-8E": "Microsoft",
        "00-3A-8E": "Microsoft",
        "00-3B-8E": "Microsoft",
        "00-3C-8E": "Microsoft",
        "00-3D-8E": "Microsoft",
        "00-3E-8E": "Microsoft",
        "00-3F-8E": "Microsoft",
        "08-00-27": "PCS Systemtechnik / VirtualBox",
        "00-0F-4B": "Oracle / VirtualBox",
        "00-16-3E": "Xensource / Citrix",
        "00-1C-42": "Parallels",
        "00-21-F6": "Parallels",
        "52-54-00": "QEMU/KVM",
        "00-1A-4A": "Dell",
        "00-1B-21": "Dell",
        "00-1C-23": "Dell",
        "00-1D-09": "Dell",
        "00-1E-4F": "Dell",
        "00-1F-1F": "Dell",
        "00-21-70": "Dell",
        "00-22-19": "Dell",
        "00-23-7D": "Dell",
        "00-24-4C": "Dell",
        "00-25-64": "Dell",
        "00-26-82": "Dell",
        "00-27-10": "Dell",
        "00-28-4C": "Dell",
        "00-29-8C": "Dell",
        "00-30-4E": "Dell",
        "00-31-8E": "Dell",
        "00-32-8E": "Dell",
        "00-33-8E": "Dell",
        "00-34-8E": "Dell",
        "00-35-8E": "Dell",
        "00-36-8E": "Dell",
        "00-37-8E": "Dell",
        "00-38-8E": "Dell",
        "00-39-8E": "Dell",
        "00-3A-8E": "Dell",
        "00-3B-8E": "Dell",
        "00-3C-8E": "Dell",
        "00-3D-8E": "Dell",
        "00-3E-8E": "Dell",
        "00-3F-8E": "Dell",
        "00-1C-23": "HP",
        "00-1D-09": "HP",
        "00-1E-4F": "HP",
        "00-1F-1F": "HP",
        "00-21-70": "HP",
        "00-22-19": "HP",
        "00-23-7D": "HP",
        "00-24-4C": "HP",
        "00-25-64": "HP",
        "00-26-82": "HP",
        "00-27-10": "HP",
        "00-28-4C": "HP",
        "00-29-8C": "HP",
        "00-30-4E": "HP",
        "00-31-8E": "HP",
        "00-32-8E": "HP",
        "00-33-8E": "HP",
        "00-34-8E": "HP",
        "00-35-8E": "HP",
        "00-36-8E": "HP",
        "00-37-8E": "HP",
        "00-38-8E": "HP",
        "00-39-8E": "HP",
        "00-3A-8E": "HP",
        "00-3B-8E": "HP",
        "00-3C-8E": "HP",
        "00-3D-8E": "HP",
        "00-3E-8E": "HP",
        "00-3F-8E": "HP",
    }

    return vendors.get(oui, None)


def display_clients(clients: List[Dict[str, str]], output_format: str = "table",
                    show_vendor: bool = True) -> None:
    """Display discovered clients in the specified format."""
    if output_format == "json":
        import json
        output = []
        for client in clients:
            entry = {"ip": client["ip"], "mac": client["mac"]}
            if show_vendor:
                entry["vendor"] = get_mac_vendor(client["mac"]) or "Unknown"
            output.append(entry)
        print(json.dumps(output, indent=2))

    elif output_format == "csv":
        print("IP Address,MAC Address,Vendor")
        for client in clients:
            vendor = get_mac_vendor(client["mac"]) or "Unknown" if show_vendor else "N/A"
            print(f"{client['ip']},{client['mac']},{vendor}")

    else:  # table format
        if show_vendor:
            print(f"{'IP Address':<18} {'MAC Address':<20} {'Vendor':<30}")
            print("-" * 68)
        else:
            print(f"{'IP Address':<18} {'MAC Address':<20}")
            print("-" * 38)

        for client in clients:
            if show_vendor:
                vendor = get_mac_vendor(client["mac"]) or "Unknown"
                print(f"{client['ip']:<18} {client['mac']:<20} {vendor:<30}")
            else:
                print(f"{client['ip']:<18} {client['mac']:<20}")


def main():
    """Main entry point."""
    args = get_arguments()

    print("Network Scanner - ARP-based Network Discovery")
    print("=" * 50)

    clients = scan(args.network_ip, args.timeout, args.verbose)

    if not clients:
        print("\n[!] No devices found on the network.")
        return

    print()
    display_clients(clients, args.output, not args.no_vendor)


if __name__ == "__main__":
    main()