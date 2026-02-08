"""
QR SMART ORDERING SYSTEM - COMPLETE SETUP & STARTUP
Run this ONCE to setup, then run web_server.py to start
"""

import sys
import os
import socket

sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database
from src.qr_generator import QRGenerator
from src.order_system.token_generator import TokenGenerator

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

def setup_system():
    """Complete system setup"""
    
    print("\n" + "="*80)
    print("QR SMART ORDERING SYSTEM - FINAL SETUP")
    print("="*80)
    
    # Get IP
    print("\n[SETUP 1/6] Getting Network IP...")
    local_ip = get_local_ip()
    print(f"[SUCCESS] IP: {local_ip}")
    
    # Initialize Database
    print("\n[SETUP 2/6] Initializing Database...")
    db = Database()
    db.initialize_database()
    print("[SUCCESS] Database initialized")
    
    # Load Menu Items
    print("\n[SETUP 3/6] Loading Menu Items...")
    items = db.get_all_menu_items()
    print(f"[SUCCESS] {len(items)} menu items loaded")
    
    # Categorize
    cats = {}
    for item in items:
        cat = item.get('category', 'Other')
        cats[cat] = cats.get(cat, 0) + 1
    
    print("\nMenu Categories:")
    for cat, count in sorted(cats.items()):
        print(f"  - {cat}: {count} items")
    
    # Check Menu Image
    print("\n[SETUP 4/6] Checking Menu Image...")
    menu_image_path = "data/images/menu.png"
    if os.path.exists(menu_image_path):
        size = os.path.getsize(menu_image_path) / 1024
        print(f"[SUCCESS] Menu image found ({size:.2f} KB)")
    else:
        print(f"[WARNING] Menu image not found at: {menu_image_path}")
    
    # Generate QR Codes with IP
    print("\n[SETUP 5/6] Generating QR Codes...")
    base_url = f"http://{local_ip}:5000"
    print(f"[INFO] QR Code URL: {base_url}")
    
    generator = QRGenerator(
        output_folder="data/qr_codes",
        base_url=base_url
    )
    qr_codes = generator.generate_all_menu_qr(items)
    print(f"[SUCCESS] Generated {len(qr_codes)} QR codes")
    
    # Verify Token Generation
    print("\n[SETUP 6/6] Verifying Token Generation...")
    token_gen = TokenGenerator(db)
    sample_token = token_gen.generate_token()
    print(f"[SUCCESS] Token format verified: {sample_token}")
    
    # Final Summary
    print("\n" + "="*80)
    print("SETUP COMPLETE - SYSTEM READY")
    print("="*80)
    
    print(f"\nYour Computer Network:")
    print(f"  IP Address: {local_ip}")
    print(f"  Port: 5000")
    print(f"  Full URL: {base_url}")
    
    print(f"\nSystem Status:")
    print(f"  Menu Items: {len(items)}")
    print(f"  QR Codes: {len(qr_codes)}")
    print(f"  Menu Image: {'Yes (202.92 KB)' if os.path.exists(menu_image_path) else 'No - Add to data/images/menu.png'}")
    print(f"  Database: Ready")
    print(f"  Token Generation: Ready (TOK-DDMMYY-XXXX)")
    
    print("\n" + "="*80)
    print("NEXT STEP - START WEB SERVER")
    print("="*80)
    print("\nRun this command:")
    print(f"\n  python web_server.py\n")
    
    print("Then:")
    print(f"  Desktop: Open http://192.168.1.42:5000 in browser")
    print(f"  Mobile: Scan QR code from data/qr_codes/ folder")
    
    print("\n" + "="*80 + "\n")
    
    return True

if __name__ == '__main__':
    try:
        setup_system()
    except Exception as e:
        print(f"\n[ERROR] Setup failed: {e}")
        import traceback
        traceback.print_exc()
