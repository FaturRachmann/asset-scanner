"""
Formatter Module
Handles the display and formatting of IT asset scan reports.
"""


def print_report(system: dict, ip: str) -> None:
    """
    Print a formatted IT Asset Quick Scan report.
    
    Args:
        system: Dictionary containing system information.
        ip: The system's IP address.
    """
    print("\n📋 IT ASSET QUICK SCAN\n")
    print(f"Hostname : {system['hostname']}")
    print(f"User     : {system['user']}")
    print(f"OS       : {system['os']}")
    print(f"CPU      : {system['cpu']}")
    print(f"RAM      : {system['ram']}")
    print(f"Disk     : {system['disk']}")
    print(f"IP       : {ip}")
