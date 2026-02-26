# IT Asset Quick Scanner

A lightweight command-line tool to quickly scan and report computer asset information without installing heavy agents.

## Features

- ✅ Hostname
- ✅ Operating System
- ✅ CPU Information
- ✅ RAM (Total Memory)
- ✅ Disk Space
- ✅ IP Address
- ✅ Logged-in User

## Project Structure

```
asset-scanner/
│
├── asset_scan.py      # Main program entry point
├── system_info.py     # System hardware & OS information
├── network_info.py    # Network configuration information
├── formatter.py       # Report output formatting
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Requirements

- Python 3.6+
- psutil library

## Installation

1. Clone or download this project:
   ```bash
   cd asset-scanner
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the scanner with a single command:

```bash
python asset_scan.py
```

## Example Output

```
📋 IT ASSET QUICK SCAN

Hostname : HR-PC-02
User     : rina
OS       : Linux 6.5
CPU      : Intel i5
RAM      : 16 GB
Disk     : 512 GB
IP       : 10.10.1.25
```

## License

MIT License
