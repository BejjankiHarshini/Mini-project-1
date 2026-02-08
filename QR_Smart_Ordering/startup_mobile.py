"""
QR Smart Ordering System - Complete Startup with Mobile Support
Generates QR codes with your computer's IP address for mobile scanning
"""

import sys
import os
import socket
import subprocess

sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database
from src.qr_generator import QRGenerator

def get_local_ip():
    """Get computer's local IP address"""
    try:
        # Connect to external host to find local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"[WARNING] Could not auto-detect IP: {e}")
        print("Using localhost - only works on this computer")
        return "localhost"

def generate_qr_codes_with_ip(ip_address, port=5000):
    """Generate QR codes with actual IP address"""
    print(f"\n[STEP] Generating QR Codes with IP: {ip_address}:{port}")
    
    db = Database()
    db.initialize_database()
    items = db.get_all_menu_items()
    
    # Generate QR codes with IP address
    base_url = f"http://{ip_address}:{port}"
    generator = QRGenerator(
        output_folder="data/qr_codes",
        base_url=base_url
    )
    
    print(f"[INFO] QR Code Link: {base_url}")
    qr_codes = generator.generate_all_menu_qr(items)
    
    print(f"[SUCCESS] Generated {len(qr_codes)} QR codes")
    return qr_codes

def main():
    print("\n" + "="*70)
    print("QR SMART ORDERING SYSTEM - MOBILE READY STARTUP")
    print("="*70)
    
    # Step 1: Get IP address
    print("\n[STEP 1] Finding Your Computer IP Address...")
    local_ip = get_local_ip()
    print(f"[SUCCESS] Your computer IP: {local_ip}")
    
    # Step 2: Initialize database
    print("\n[STEP 2] Initializing Database...")
    db = Database()
    db.initialize_database()
    items = db.get_all_menu_items()
    print(f"[SUCCESS] Loaded {len(items)} menu items")
    
    # Step 3: Check menu image
    print("\n[STEP 3] Checking Menu Image...")
    menu_image_path = "data/images/menu.png"
    if os.path.exists(menu_image_path):
        size = os.path.getsize(menu_image_path) / 1024
        print(f"[SUCCESS] Menu image found ({size:.2f} KB)")
    else:
        print(f"[WARNING] Menu image not found at {menu_image_path}")
    
    # Step 4: Generate QR codes with IP
    print("\n[STEP 4] Generating QR Codes with Your IP...")
    base_url = f"http://{local_ip}:5000"
    generator = QRGenerator(
        output_folder="data/qr_codes",
        base_url=base_url
    )
    
    print(f"[INFO] QR Code Link: {base_url}")
    qr_codes = generator.generate_all_menu_qr(items)
    print(f"[SUCCESS] Generated {len(qr_codes)} QR codes")
    print(f"  - QR codes contain: {base_url}")
    print(f"  - Location: data/qr_codes/")
    
    # Step 5: Show instructions
    print("\n" + "="*70)
    print("READY TO START - FOLLOW THESE STEPS:")
    print("="*70)
    
    print(f"\n[STEP 1] Start the web server by running:")
    print(f"   python web_server.py")
    
    print(f"\n[STEP 2] Desktop/Laptop Access:")
    print(f"   - Open browser: http://localhost:5000")
    print(f"   - OR: http://{local_ip}:5000")
    
    print(f"\n[STEP 3] Mobile Phone Access (SCAN QR CODE):")
    print(f"   - Find QR codes in: data/qr_codes/")
    print(f"   - Use Google Lens to scan")
    print(f"   - Opens: {base_url}")
    print(f"   - Shows menu and items")
    print(f"   - Click items to add to cart")
    print(f"   - Checkout to get token")
    
    print(f"\n[STEP 4] Make sure:")
    print(f"   - Mobile phone is on SAME WiFi as this computer")
    print(f"   - Web server (python web_server.py) is running")
    print(f"   - QR codes are generated")
    
    print(f"\n[IMPORTANT] Your Network Address: {local_ip}")
    print(f"[IMPORTANT] Port: 5000")
    print(f"[IMPORTANT] Full URL: {base_url}")
    
    print("\n" + "="*70)
    print("SYSTEM CONFIGURATION:")
    print("="*70)
    print(f"Menu Items: {len(items)}")
    print(f"  - Vegetarian: {len([i for i in items if i.get('category') == 'Vegetarian'])} items")
    print(f"  - Egg Items: {len([i for i in items if i.get('category') == 'Egg Items'])} items")
    print(f"  - Chicken Items: {len([i for i in items if i.get('category') == 'Chicken Items'])} items")
    print(f"\nQR Codes Generated: {len(qr_codes)}")
    print(f"Token Format: TOK-DDMMYY-XXXX (Auto-generated on checkout)")
    print(f"Menu Image: {os.path.exists(menu_image_path)} (202.92 KB)")
    
    print("\n" + "="*70)
    print("NEXT COMMAND TO RUN:")
    print("="*70)
    print(f"\npython web_server.py\n")
    print("="*70 + "\n")

if __name__ == '__main__':
    main()
