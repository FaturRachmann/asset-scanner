"""
System Information Module
Collects hardware and OS information from the host system.
"""

import platform
import psutil
import socket
import getpass


def get_system_info() -> dict:
    """
    Gather comprehensive system information.
    
    Returns:
        dict: Contains hostname, user, OS, CPU, RAM, and disk information.
    """
    info = {}

    # Hostname and User
    info["hostname"] = socket.gethostname()
    info["user"] = getpass.getuser()

    # Operating System
    info["os"] = f"{platform.system()} {platform.release()}"

    # CPU Information
    info["cpu"] = platform.processor() or "Unknown"

    # RAM (Total Memory)
    ram_gb = round(psutil.virtual_memory().total / (1024 ** 3))
    info["ram"] = f"{ram_gb} GB"

    # Disk (Root Partition Total)
    disk = psutil.disk_usage("/")
    disk_gb = round(disk.total / (1024 ** 3))
    info["disk"] = f"{disk_gb} GB"

    return info
