#!/usr/bin/env python3
"""
IT Asset Quick Scanner
A lightweight tool to quickly scan and report computer asset information.

Usage:
    python asset_scan.py
"""

from system_info import get_system_info
from network_info import get_ip_address
from formatter import print_report


def main():
    """Main entry point for the asset scanner."""
    system = get_system_info()
    ip = get_ip_address()
    print_report(system, ip)


if __name__ == "__main__":
    main()
