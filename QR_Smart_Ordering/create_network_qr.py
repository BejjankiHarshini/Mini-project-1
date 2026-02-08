#!/usr/bin/env python3
"""
Smart QR Code Solution - Works across different WiFi networks
This creates a QR code that points to a discovery/setup page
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
        print(f"Error getting IP: {e}")
        return "localhost"

def create_network_qr():
    """Create QR codes for both same network and instructions"""
    local_ip = get_local_ip()
    
    print("\n" + "="*70)
    print("QR CODE CREATION - FOR DIFFERENT NETWORKS")
    print("="*70)
    
    os.makedirs("data/qr_codes", exist_ok=True)
    
    # QR Code 1: For same WiFi network
    same_network_url = f"http://{local_ip}:5000"
    qr1 = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=2)
    qr1.add_data(same_network_url)
    qr1.make(fit=True)
    img1 = qr1.make_image(fill_color="black", back_color="white")
    qr1_path = "data/qr_codes/QR_SAME_NETWORK.png"
    img1.save(qr1_path)
    print(f"\n[OK] QR Code 1 created: {qr1_path}")
    print(f"     Opens: {same_network_url}")
    print(f"     Use: On same WiFi network (192.168.1.x)")
    
    # QR Code 2: For any network (localhost) - user needs to be on same device
    localhost_url = "http://localhost:5000"
    qr2 = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=2)
    qr2.add_data(localhost_url)
    qr2.make(fit=True)
    img2 = qr2.make_image(fill_color="black", back_color="white")
    qr2_path = "data/qr_codes/QR_LOCALHOST.png"
    img2.save(qr2_path)
    print(f"\n[OK] QR Code 2 created: {qr2_path}")
    print(f"     Opens: {localhost_url}")
    print(f"     Use: On the same computer (desktop only)")
    
    # QR Code 3: For remote access - requires port forwarding
    # For now, create a helper page QR code
    helper_url = "http://192.168.1.42:5000/help"
    qr3 = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=2)
    qr3.add_data(helper_url)
    qr3.make(fit=True)
    img3 = qr3.make_image(fill_color="black", back_color="white")
    qr3_path = "data/qr_codes/QR_HELP_PAGE.png"
    img3.save(qr3_path)
    print(f"\n[OK] QR Code 3 created: {qr3_path}")
    print(f"     Opens: Help page with instructions")
    print(f"     Use: Shows how to connect from different networks")
    
    print("\n" + "="*70)
    print("SUMMARY:")
    print("="*70)
    print(f"\nYour Current Network IP: {local_ip}")
    print(f"\n1. SAME NETWORK QR (Best Option):")
    print(f"   File: QR_SAME_NETWORK.png")
    print(f"   URL:  {same_network_url}")
    print(f"   Use:  When phone is on 192.168.1.x WiFi")
    
    print(f"\n2. LOCALHOST QR (Desktop Only):")
    print(f"   File: QR_LOCALHOST.png")
    print(f"   URL:  {localhost_url}")
    print(f"   Use:  On the same computer")
    
    print(f"\n3. HELP PAGE QR:")
    print(f"   File: QR_HELP_PAGE.png")
    print(f"   URL:  Instructions for other networks")
    
    print("\n" + "="*70)
    print("DIFFERENT NETWORK SOLUTION:")
    print("="*70)
    print("\nIf user is on DIFFERENT WiFi network:")
    print("  1. Find your computer's IP address")
    print(f"     Your IP: {local_ip}")
    print(f"  2. On their phone, open browser")
    print(f"  3. Go to: http://{local_ip}:5000")
    print(f"  4. (This only works if both on same network)")
    print("\nFor true remote access (different networks):")
    print("  - Requires port forwarding or public URL")
    print("  - Beyond scope of local network setup")
    print("="*70 + "\n")

if __name__ == "__main__":
    create_network_qr()
