import ipaddress
import struct
import socket


class IPCalculatorUtility:
    """Utility class for IP address calculations"""

    @staticmethod
    def ip_to_binary(ip_string):
        """Convert IP address to binary format"""
        try:
            ip = ipaddress.IPv4Address(ip_string)
            return bin(int(ip))[2:].zfill(32)
        except ipaddress.AddressValueError:
            raise ValueError(f"Invalid IP address: {ip_string}")

    @staticmethod
    def subnet_mask_to_cidr(mask_string):
        """Convert subnet mask to CIDR notation"""
        try:
            mask = ipaddress.IPv4Address(mask_string)
            return bin(int(mask)).count('1')
        except ipaddress.AddressValueError:
            raise ValueError(f"Invalid subnet mask: {mask_string}")

    @staticmethod
    def cidr_to_subnet_mask(cidr):
        """Convert CIDR to subnet mask"""
        try:
            cidr = int(cidr)
            if not 0 <= cidr <= 32:
                raise ValueError("CIDR must be between 0 and 32")
            mask = (0xFFFFFFFF >> (32 - cidr)) << (32 - cidr)
            return str(ipaddress.IPv4Address(mask))
        except (ValueError, TypeError):
            raise ValueError(f"Invalid CIDR: {cidr}")

    @staticmethod
    def calculate_network_info(ip_string, subnet_string):
        """Calculate comprehensive network information"""
        try:
            # Parse CIDR if provided with /
            if '/' in subnet_string:
                cidr = int(subnet_string.split('/')[1])
            else:
                cidr = IPCalculatorUtility.subnet_mask_to_cidr(subnet_string)

            # Create network
            network = ipaddress.IPv4Network(f"{ip_string}/{cidr}", strict=False)

            return {
                'network_address': str(network.network_address),
                'broadcast_address': str(network.broadcast_address),
                'netmask': str(network.netmask),
                'cidr': f"/{cidr}",
                'usable_hosts': network.num_addresses - 2 if network.num_addresses > 2 else 0,
                'total_addresses': network.num_addresses,
                'first_usable_host': str(list(network.hosts())[0]) if network.num_addresses > 2 else "N/A",
                'last_usable_host': str(list(network.hosts())[-1]) if network.num_addresses > 2 else "N/A",
                'network_class': IPCalculatorUtility.get_network_class(str(network.network_address)),
                'is_private': network.is_private,
                'is_loopback': network.is_loopback,
                'is_multicast': network.is_multicast,
                'ip_version': 'IPv4',
            }
        except Exception as e:
            raise ValueError(f"Error calculating network info: {str(e)}")

    @staticmethod
    def get_network_class(ip_string):
        """Determine the class of the IP address"""
        try:
            ip = ipaddress.IPv4Address(ip_string)
            first_octet = int(str(ip).split('.')[0])

            if 1 <= first_octet <= 126:
                return 'Class A'
            elif 128 <= first_octet <= 191:
                return 'Class B'
            elif 192 <= first_octet <= 223:
                return 'Class C'
            elif 224 <= first_octet <= 239:
                return 'Class D (Multicast)'
            elif 240 <= first_octet <= 255:
                return 'Class E (Reserved)'
            else:
                return 'Unknown'
        except ipaddress.AddressValueError:
            return 'Invalid IP'

    @staticmethod
    def validate_ip_address(ip_string):
        """Validate if string is a valid IPv4 address"""
        try:
            ipaddress.IPv4Address(ip_string)
            return True
        except (ipaddress.AddressValueError, ValueError):
            return False

    @staticmethod
    def validate_subnet_mask(mask_string):
        """Validate subnet mask"""
        try:
            ipaddress.IPv4Address(mask_string)
            return True
        except (ipaddress.AddressValueError, ValueError):
            return False

    @staticmethod
    def subnetting(network_string, num_subnets):
        """Divide a network into smaller subnets"""
        try:
            network = ipaddress.IPv4Network(network_string, strict=False)
            num_subnets = int(num_subnets)

            if num_subnets < 2:
                raise ValueError("Number of subnets must be at least 2")

            # Calculate required bits
            import math
            bits_needed = math.ceil(math.log2(num_subnets))
            new_cidr = network.prefixlen + bits_needed

            if new_cidr > 32:
                raise ValueError(f"Cannot create {num_subnets} subnets from this network")

            subnets = list(network.subnets(new_prefix=new_cidr))[:num_subnets]

            return [
                {
                    'network': str(subnet),
                    'network_address': str(subnet.network_address),
                    'broadcast_address': str(subnet.broadcast_address),
                    'usable_hosts': subnet.num_addresses - 2 if subnet.num_addresses > 2 else 0,
                    'first_usable_host': str(list(subnet.hosts())[0]) if subnet.num_addresses > 2 else "N/A",
                    'last_usable_host': str(list(subnet.hosts())[-1]) if subnet.num_addresses > 2 else "N/A",
                }
                for subnet in subnets
            ]
        except Exception as e:
            raise ValueError(f"Error during subnetting: {str(e)}")

