#!/usr/bin/env python3
"""
Create a MAIN QR CODE that opens the website homepage
This is the easiest QR code to use - just scan it to open the ordering system
"""

import qrcode
import os
import socket


def get_local_ip():
    """Get the local IP address"""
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
        print(f"Could not get local IP: {e}")
        return "localhost"


def create_master_qr():
    """Create a main QR code for the website"""
    local_ip = get_local_ip()
    website_url = f"http://{local_ip}:5000"
    
    print("\n" + "="*60)
    print("CREATING MASTER QR CODE")
    print("="*60)
    print(f"\n[INFO] Website URL: {website_url}")
    
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    
    qr.add_data(website_url)
    qr.make(fit=True)
    
    # Create image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save in multiple locations for easy access
    os.makedirs("data/qr_codes", exist_ok=True)
    
    master_qr_path = "data/qr_codes/MAIN_QR_CODE.png"
    img.save(master_qr_path)
    
    print(f"\n[SUCCESS] Master QR code created!")
    print(f"[LOCATION] {os.path.abspath(master_qr_path)}")
    print(f"\n[HOW TO USE]")
    print(f"  1. Open the file: data/qr_codes/MAIN_QR_CODE.png")
    print(f"  2. Print or display it on your screen")
    print(f"  3. Scan with your phone camera")
    print(f"  4. It will open: {website_url}")
    
    print("\n" + "="*60)
    print("BEFORE SCANNING:")
    print("="*60)
    print("✓ Make sure web_server.py is running:")
    print("  python web_server.py")
    print("\n✓ Your phone must be on the SAME WiFi network")
    print("\n✓ Then scan the QR code!")
    print("="*60 + "\n")
    
    return master_qr_path


if __name__ == "__main__":
    create_master_qr()
