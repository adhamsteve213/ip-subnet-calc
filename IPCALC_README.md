# IP Calculator - Django Application

A comprehensive IP address calculator and networking tool built with Django.

## Features

✨ **IP Calculator**
- Calculate network information from IP address and subnet mask
- Convert between subnet masks and CIDR notation
- Display network class, usable hosts, and address ranges
- Identify private, loopback, and multicast networks

🔀 **Subnetting Tool**
- Divide networks into smaller subnets
- Calculate network ranges and usable hosts for each subnet
- Support for CIDR notation input

🔧 **Quick Tools**
- IP to Binary conversion
- Subnet mask to CIDR conversion
- CIDR to Subnet mask conversion
- Real-time calculations

## Installation

1. Ensure Python 3.8+ is installed
2. The `ipcalc` app is already added to INSTALLED_APPS
3. No additional dependencies are needed (uses Python's built-in `ipaddress` module)

## Running the Application

### Start the Development Server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

### Access the IP Calculator

Visit: `http://127.0.0.1:8000/ipcalc/`

### Access the Subnetting Calculator

Visit: `http://127.0.0.1:8000/ipcalc/subnetting/`

## Usage Examples

### Basic IP Calculation
1. Enter IP Address: `192.168.1.0`
2. Enter Subnet Mask: `255.255.255.0` or `/24`
3. Click Calculate

**Results:**
- Network Address: 192.168.1.0
- Broadcast Address: 192.168.1.255
- Usable Hosts: 254
- First Usable Host: 192.168.1.1
- Last Usable Host: 192.168.1.254

### Subnetting Example
1. Enter Network: `192.168.0.0/24`
2. Number of Subnets: `4`
3. Click Calculate Subnets

**Results:**
Will divide the network into 4 subnets with their respective ranges and host counts.

## Quick Reference

### Common CIDR Values
- /8 = 255.0.0.0 (Class A)
- /16 = 255.255.0.0 (Class B)
- /24 = 255.255.255.0 (Class C)
- /32 = 255.255.255.255 (Single Host)

### Network Classes
- Class A: 1-126 (First octet)
- Class B: 128-191 (First octet)
- Class C: 192-223 (First octet)
- Class D: 224-239 (Multicast)
- Class E: 240-255 (Reserved)

## API Endpoints

### Calculate Network Information
**Endpoint:** `/ipcalc/`
**Method:** POST
**Parameters:**
- `ip_address`: IP address
- `subnet_mask`: Subnet mask or CIDR notation

### Subnetting
**Endpoint:** `/ipcalc/subnetting/`
**Method:** POST
**Parameters:**
- `network`: Network in CIDR notation
- `num_subnets`: Number of subnets to create

### IP Tools API
**Endpoint:** `/ipcalc/api/tools/`
**Method:** POST
**Actions:**
- `ip_to_binary`: Convert IP to binary
- `subnet_to_cidr`: Convert subnet mask to CIDR
- `cidr_to_subnet`: Convert CIDR to subnet mask

## Files Structure

```
ipcalc/
├── forms.py           # Django forms for input validation
├── utils.py           # IP calculation utilities
├── views.py           # View handlers
├── urls.py            # URL routing
├── models.py          # Database models (empty - no DB needed)
├── admin.py           # Django admin configuration
└── apps.py            # App configuration

templates/ipcalc/
├── calculator.html    # Main IP calculator interface
└── subnetting.html    # Subnetting calculator interface
```

## Technology Stack

- **Framework:** Django 6.0.3
- **Frontend:** Bootstrap 5.3.0
- **Backend:** Python 3.13 (with ipaddress module)
- **Database:** SQLite (default, no models required)

## Notes

- All calculations use Python's built-in `ipaddress` module for accuracy
- The subnetting tool divides networks into power-of-2 subnet counts
- Supports IPv4 addresses only (IPv6 support can be added)
- No database models are used - purely calculation-based

## Troubleshooting

**Port already in use?**
```bash
python manage.py runserver 8001
```
Then visit `http://127.0.0.1:8001/ipcalc/`

**Templates not found?**
Ensure the templates directory structure is:
```
templates/
└── ipcalc/
    ├── calculator.html
    └── subnetting.html
```

**Module import errors?**
Ensure you're using the correct Python virtual environment:
```bash
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On Linux/Mac
```

## Author
Created as a Django learning project for networking professionals and students.

## License
Open source - feel free to use and modify.

