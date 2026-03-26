#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'DjangoProject2.settings')
sys.path.insert(0, os.path.dirname(__file__))

django.setup()

# Test imports
from ipcalc.forms import IPCalculatorForm
from ipcalc.utils import IPCalculatorUtility
from ipcalc.views import IPCalculatorView

print("✓ All imports successful!")
print("✓ IPCalculatorForm loaded")
print("✓ IPCalculatorUtility loaded")
print("✓ IPCalculatorView loaded")

# Test utility
try:
    result = IPCalculatorUtility.calculate_network_info('192.168.1.0', '255.255.255.0')
    print(f"✓ Test calculation successful: Network {result['network_address']}")
except Exception as e:
    print(f"✗ Error in calculation: {e}")

print("\n✓ IP Calculator app is ready to use!")
print("Start the server with: python manage.py runserver")
print("Then visit: http://127.0.0.1:8000/ipcalc/")

