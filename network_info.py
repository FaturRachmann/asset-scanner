"""
Network Information Module
Collects network configuration information from the host system.
"""

import socket


def get_ip_address() -> str:
    """
    Get the primary IP address of the system.
    
    Uses a connection-based approach to determine the outbound IP address,
    which is typically the most relevant network interface.
    
    Returns:
        str: The system's primary IP address.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Connect to a public DNS server (doesn't actually send data)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()

    return ip
