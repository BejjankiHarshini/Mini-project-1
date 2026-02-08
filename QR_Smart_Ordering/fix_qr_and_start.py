#!/usr/bin/env python3
"""
Fix QR codes with correct network IP and start web server
"""
import sys
import os
import subprocess
import socket
import time

def get_local_ip():
    """Get local network IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.42"  # Fallback

def main():
    os.chdir(r"c:\Users\bejja\Mini project 1\QR_Smart_Ordering")
    sys.path.insert(0, '.')
    
    # Get IP address
    ip_address = get_local_ip()
    print(f"📱 Network IP: {ip_address}")
    
    try:
        from src.database.db_manager import Database
        from src.qr_generator import QRGenerator
        
        # Get all menu items
        print("📊 Loading menu items...")
        db = Database()
        items = db.get_all_menu_items()
        print(f"✅ Loaded {len(items)} menu items")
        
        # Regenerate QR codes with correct IP
        print(f"\n🔄 Regenerating QR codes with network IP: http://{ip_address}:5000")
        generator = QRGenerator(base_url=f'http://{ip_address}:5000')
        qr_codes = generator.generate_all_menu_qr(items)
        
        print(f"\n✨ QR codes regenerated successfully!")
        print(f"📁 Location: data/qr_codes/menu_qr.png")
        print(f"🌐 Access URL: http://{ip_address}:5000")
        print(f"\n" + "="*50)
        print(f"✅ Now you can scan the QR code from mobile!")
        print(f"="*50)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Now start web server
    print(f"\n🚀 Starting web server...")
    try:
        subprocess.Popen(['python', 'web_server.py'])
        print("✅ Web server started!")
        print(f"\n📱 Mobile users: Visit http://{ip_address}:5000")
        print(f"💻 Desktop: Visit http://localhost:5000")
        time.sleep(2)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
