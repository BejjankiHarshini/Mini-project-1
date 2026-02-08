#!/usr/bin/env python3
"""
Generate QR codes for the Smart Ordering System
QR codes will contain URLs that open the website when scanned
"""

import sys
import os
import socket
import shutil

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.database.db_manager import Database
from src.qr_module.qr_generator import QRCodeGenerator


def get_local_ip():
    """Get the local IP address for QR code URLs"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        
        if local_ip.startswith('127.'):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        
        return local_ip
    except Exception as e:
        print(f"[WARNING] Could not get local IP: {e}")
        return "localhost"


def main():
    print("\n" + "="*60)
    print("QR CODE GENERATION SYSTEM")
    print("="*60)
    
    # Get local IP
    local_ip = get_local_ip()
    print(f"\n[INFO] Your computer's IP address: {local_ip}")
    print(f"[INFO] Website URL: http://{local_ip}:5000")
    print(f"[INFO] This URL will be embedded in all QR codes")
    print(f"\n[NOTE] Make sure:")
    print(f"  1. The web server is running (python web_server.py)")
    print(f"  2. Your phone is connected to the same WiFi network")
    print(f"  3. Port 5000 is accessible from your network")
    
    # Initialize database
    print("\n[STEP 1] Initializing database...")
    db = Database()
    db.initialize_database()
    items = db.get_all_menu_items()
    
    if not items:
        print("[ERROR] No menu items found in database!")
        print("[INFO] Run 'python final_setup.py' first to add menu items")
        return
    
    print(f"[SUCCESS] Found {len(items)} menu items")
    
    # Clear old QR codes
    print("\n[STEP 2] Clearing old QR codes...")
    qr_dir = "data/qr_codes"
    if os.path.exists(qr_dir):
        try:
            shutil.rmtree(qr_dir)
            print(f"[SUCCESS] Cleared {qr_dir}")
        except Exception as e:
            print(f"[WARNING] Could not clear directory: {e}")
    
    # Generate new QR codes
    print("\n[STEP 3] Generating new QR codes with website URLs...")
    base_url = f"http://{local_ip}:5000"
    qr_generator = QRCodeGenerator(base_url=base_url)
    
    qr_paths = qr_generator.generate_batch_qr_codes(items)
    
    print(f"\n[SUCCESS] Generated {len(qr_paths)} QR codes!")
    print(f"[INFO] QR codes saved to: {qr_dir}")
    
    # Show sample QR info
    if qr_paths:
        print(f"\n[SAMPLE QR CODE]")
        print(f"  File: {qr_paths[0]}")
        print(f"  Opens: {base_url}")
    
    print("\n" + "="*60)
    print("NEXT STEPS:")
    print("="*60)
    print("1. Start the web server: python web_server.py")
    print("2. Print the QR codes from data/qr_codes/ folder")
    print("3. Scan with your mobile phone")
    print("4. The website should open automatically!")
    print("\n[TIP] If QR codes don't work:")
    print("  - Check that web server is running")
    print("  - Verify your phone can access http://{local_ip}:5000")
    print("  - Regenerate QR codes with this script")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
