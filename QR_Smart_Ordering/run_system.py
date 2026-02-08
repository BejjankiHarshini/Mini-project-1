"""
QR Smart Ordering System - Final Startup
Complete system with:
- Menu display with image
- Item ordering (52 items)
- Cart management
- Token generation on checkout
- Receipt display
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database
from src.qr_generator import QRGenerator

def main():
    print("\n" + "="*60)
    print("QR SMART ORDERING SYSTEM - FINAL STARTUP")
    print("="*60)
    
    # Initialize database
    print("\n[STEP 1] Initializing Database...")
    db = Database()
    db.initialize_database()
    
    # Check menu
    items = db.get_all_menu_items()
    print(f"[SUCCESS] Database loaded with {len(items)} menu items")
    
    # Display menu summary
    categories = {}
    for item in items:
        cat = item.get('category', 'Other')
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += 1
    
    print("\n[STEP 2] Menu Summary:")
    for cat, count in sorted(categories.items()):
        print(f"  - {cat}: {count} items")
    
    # Check menu image
    print("\n[STEP 3] Checking Menu Image...")
    menu_image_path = "data/images/menu.png"
    if os.path.exists(menu_image_path):
        size = os.path.getsize(menu_image_path) / 1024
        print(f"[SUCCESS] Menu image found ({size:.2f} KB)")
    else:
        print("[WARNING] Menu image not found at data/images/menu.png")
    
    # Generate QR codes
    print("\n[STEP 4] Generating QR Codes...")
    try:
        generator = QRGenerator(
            output_folder="data/qr_codes",
            base_url="http://localhost:5000"
        )
        qr_codes = generator.generate_all_menu_qr(items)
        print(f"[SUCCESS] Generated {len(qr_codes)} QR codes")
        print(f"  - Main menu QR: menu_qr.png")
        print(f"  - Item QR codes: {len(qr_codes)-1} codes")
    except Exception as e:
        print(f"[WARNING] QR generation: {e}")
    
    # Token generation info
    print("\n[STEP 5] Token Generation:")
    from src.order_system.token_generator import TokenGenerator
    token_gen = TokenGenerator(db)
    sample_token = token_gen.generate_token()
    print(f"[SUCCESS] Token format: {sample_token}")
    print(f"  - Format: TOK-DDMMYY-XXXX")
    print(f"  - New token for each checkout")
    print(f"  - Daily counter resets")
    
    # Summary
    print("\n" + "="*60)
    print("SYSTEM READY TO RUN")
    print("="*60)
    print("\n[INSTRUCTIONS]")
    print("1. Start web server:")
    print("   python web_server.py")
    print("\n2. Access ordering system:")
    print("   - Desktop: http://localhost:5000")
    print("   - Mobile: Scan any QR code from data/qr_codes/")
    print("\n3. Students can:")
    print("   - View menu image at top")
    print("   - Browse 52 food items")
    print("   - Add items to cart")
    print("   - Checkout and get token")
    print("\n4. Token is generated automatically on checkout")
    print("   - Unique token: TOK-DDMMYY-XXXX")
    print("   - Stored in database")
    print("   - Displayed on receipt")
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    main()
