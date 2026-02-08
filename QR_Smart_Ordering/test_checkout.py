#!/usr/bin/env python3
"""Test the checkout flow"""

import requests
import json
import time
import sys

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = "http://127.0.0.1:5000"
TIMEOUT = 5

# Create a session to maintain cookies/session
session = requests.Session()

print("[1] Testing GET menu...")
try:
    response = session.get(f"{BASE_URL}/", timeout=TIMEOUT)
    print(f"OK Status: {response.status_code}")
except Exception as e:
    print(f"ERROR Error: {e}")
    exit(1)

print("\n[2] Testing add to cart...")
try:
    response = session.post(
        f"{BASE_URL}/api/add-to-cart",
        json={
            "item_id": "CHICKEN_RICE_1",
            "name": "CHICKEN RICE",
            "price": 120.0
        },
        timeout=TIMEOUT
    )
    print(f"OK Status: {response.status_code}")
    print(f"  Response: {response.json()}")
except Exception as e:
    print(f"ERROR Error: {e}")

print("\n[3] Testing checkout...")
try:
    response = session.post(
        f"{BASE_URL}/api/checkout",
        json={
            "student_id": "STU999",
            "payment_method": "Cash"
        },
        timeout=TIMEOUT
    )
    print(f"OK Status: {response.status_code}")
    data = response.json()
    print(f"  Response: {json.dumps(data, indent=2)}")
    
    if data.get('success'):
        order_id = data.get('order_id')
        print(f"\n[4] Testing receipt for order {order_id}...")
        
        receipt_response = session.get(
            f"{BASE_URL}/receipt/{order_id}",
            timeout=TIMEOUT
        )
        print(f"OK Status: {receipt_response.status_code}")
        if receipt_response.status_code == 200:
            if "error" in receipt_response.text.lower():
                print(f"  ERROR Error in response:\n{receipt_response.text[:1000]}")
            else:
                print(f"  OK Receipt loaded successfully ({len(receipt_response.text)} bytes)")
        else:
            print(f"  Response: {receipt_response.text[:1000]}")
except Exception as e:
    print(f"ERROR Error: {e}")
    import traceback
    traceback.print_exc()
