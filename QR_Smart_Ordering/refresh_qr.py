"""
QR Code Refresh Script - Regenerate all QR codes with current IP
"""

import sys
import os
import socket

sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database
from src.qr_generator import QRGenerator

def get_local_ip():
    """Get computer's local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def refresh_qr_codes():
    """Refresh all QR codes"""
    
    print("\n" + "="*80)
    print("QR CODE REFRESH - REGENERATING ALL CODES")
    print("="*80 + "\n")
    
    # Get IP
    print("[1/4] Getting Network IP...")
    local_ip = get_local_ip()
    print(f"[SUCCESS] IP: {local_ip}\n")
    
    # Load database
    print("[2/4] Loading Database...")
    db = Database()
    db.initialize_database()
    items = db.get_all_menu_items()
    print(f"[SUCCESS] {len(items)} menu items loaded\n")
    
    # Generate QR codes
    print("[3/4] Generating QR Codes...")
    base_url = f"http://{local_ip}:5000"
    print(f"[INFO] QR Code URL: {base_url}")
    
    generator = QRGenerator(
        output_folder="data/qr_codes",
        base_url=base_url
    )
    qr_codes = generator.generate_all_menu_qr(items)
    print(f"[SUCCESS] Generated {len(qr_codes)} QR codes\n")
    
    # Display results
    print("[4/4] QR Code Summary...")
    print("-"*80)
    print(f"Main QR Code: data/qr_codes/menu_qr.png")
    print(f"Item QR Codes: {len(qr_codes) - 1} individual items")
    print(f"Total QR Codes: {len(qr_codes)}")
    print(f"URL in QR: {base_url}")
    print("-"*80 + "\n")
    
    print("="*80)
    print("✅ QR CODES REFRESHED SUCCESSFULLY")
    print("="*80)
    print(f"\nYour QR codes now point to: {base_url}")
    print(f"Location: data/qr_codes/ folder\n")
    
    return True

if __name__ == '__main__':
    try:
        refresh_qr_codes()
    except Exception as e:
        print(f"\n[ERROR] QR Refresh failed: {e}")
        import traceback
        traceback.print_exc()
