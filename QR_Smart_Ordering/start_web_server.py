"""
QR Smart Ordering System - Web Server Startup Script
Generates QR codes with HTTP links and starts Flask web server
"""

import os
import sys
import qrcode
from datetime import datetime

# Add project path
sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database
from src.qr_generator import QRGenerator


def generate_qr_codes():
    """Generate HTTP-linked QR codes for all menu items"""
    print("\n" + "="*60)
    print("QR CODE GENERATION")
    print("="*60)
    
    try:
        # Initialize database
        db = Database()
        db.initialize_database()
        
        # Get menu items
        items = db.get_all_menu_items()
        
        if not items:
            print("[WARNING] No menu items found. Please add items first.")
            return False
        
        # Generate QR codes with HTTP links
        generator = QRGenerator(
            output_folder="data/qr_codes",
            base_url="http://localhost:5000"
        )
        
        print(f"\n[INFO] Generating {len(items) + 1} QR codes...\n")
        
        qr_codes = generator.generate_all_menu_qr(items)
        
        print(f"\n[SUCCESS] Successfully generated {len(qr_codes)} QR codes!")
        print(f"[INFO] Location: data/qr_codes/")
        
        # Display QR code information
        print("\n" + "-"*60)
        print("QR CODE INFORMATION:")
        print("-"*60)
        
        for qr in qr_codes:
            if qr['type'] == 'menu':
                print(f"\n[MAIN MENU]")
                print(f"   File: {os.path.basename(qr['qr_file'])}")
                print(f"   Link: {qr['link']}")
            else:
                print(f"\n[ITEM] {qr['name']}")
                print(f"   ID: {qr['item_id']}")
                print(f"   File: {os.path.basename(qr['qr_file'])}")
        
        print("\n" + "="*60)
        return True
        
    except Exception as e:
        print(f"[ERROR] Error generating QR codes: {e}")
        import traceback
        traceback.print_exc()
        return False


def check_menu_image():
    """Check if menu image is present"""
    menu_image_path = "data/images/menu.png"
    
    print("\n" + "="*60)
    print("MENU IMAGE CHECK")
    print("="*60)
    
    if os.path.exists(menu_image_path):
        file_size = os.path.getsize(menu_image_path)
        print(f"\n[SUCCESS] Menu image found!")
        print(f"   Path: {menu_image_path}")
        print(f"   Size: {file_size / 1024:.2f} KB")
    else:
        print(f"\n[WARNING] Menu image NOT found!")
        print(f"   Expected path: {menu_image_path}")
        print(f"   Please add your menu image here.")
    
    print("="*60)


def display_qr_codes():
    """Display list of generated QR codes"""
    qr_folder = "data/qr_codes"
    
    if not os.path.exists(qr_folder):
        print("[WARNING] No QR codes found yet.")
        return
    
    qr_files = [f for f in os.listdir(qr_folder) if f.endswith('.png')]
    
    print("\n" + "="*60)
    print("AVAILABLE QR CODES")
    print("="*60)
    print(f"\nFound {len(qr_files)} QR code(s):\n")
    
    for i, qr_file in enumerate(qr_files, 1):
        print(f"{i}. {qr_file}")
    
    print("\n" + "="*60)


def main():
    """Main startup routine"""
    print("\n")
    print("="*60)
    print("QR SMART ORDERING SYSTEM - WEB SERVER STARTUP".center(60))
    print("="*60)
    
    # Check menu image
    check_menu_image()
    
    # Generate QR codes
    qr_success = generate_qr_codes()
    
    # Display QR codes
    display_qr_codes()
    
    # Show startup information
    print("\n" + "="*60)
    print("STARTING WEB SERVER")
    print("="*60)
    print(f"\n[INFO] Web Server URL: http://localhost:5000")
    print(f"[INFO] Scan QR codes with Google Lens to access menu")
    print(f"[INFO] Students can order and get token numbers")
    print(f"\n[STATUS] Server starting...")
    print("="*60 + "\n")
    
    # Start Flask server
    try:
        from web_server import app
        print("[SUCCESS] Flask app loaded successfully!")
        print("\n[INFO] Starting server on http://0.0.0.0:5000...")
        print("[INFO] Press Ctrl+C to stop\n")
        
        app.run(debug=False, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"[ERROR] Error importing Flask app: {e}")
        print("Make sure all dependencies are installed:")
        print("  pip install flask qrcode pillow")
    except Exception as e:
        print(f"[ERROR] Server error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
