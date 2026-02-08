#!/usr/bin/env python3
"""
Quick Start Guide for QR Code Scanning
Follow these steps to get your ordering system working
"""

import os
import socket


def get_local_ip():
    """Get local IP"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        if local_ip.startswith('127.'):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        return local_ip
    except:
        return "192.168.x.x"


def show_quick_start():
    local_ip = get_local_ip()
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  SMART ORDERING SYSTEM - QUICK START GUIDE".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    print("\n📱 YOUR SETUP:")
    print("─" * 70)
    print(f"  Your Computer IP:  {local_ip}")
    print(f"  Website URL:       http://{local_ip}:5000")
    print(f"  QR Code Location:  data/qr_codes/MAIN_QR_CODE.png")
    
    print("\n✅ STEP 1: START THE WEB SERVER")
    print("─" * 70)
    print("  Run this command in a terminal:")
    print("  python web_server.py")
    print("  ")
    print("  You should see:")
    print("  [INFO] QR Smart Ordering System - Web Server")
    
    print("\n✅ STEP 2: OPEN THE QR CODE")
    print("─" * 70)
    print("  1. Go to folder: data/qr_codes/")
    print("  2. Find: MAIN_QR_CODE.png")
    print("  3. Double-click to open it")
    print("  4. You can also print it")
    
    print("\n✅ STEP 3: SCAN THE QR CODE")
    print("─" * 70)
    print("  1. Get your phone")
    print("  2. Open camera app")
    print("  3. Point at the QR code")
    print("  4. Tap the notification that appears")
    print("  5. Website opens in browser!")
    
    print("\n⚠️  IMPORTANT:")
    print("─" * 70)
    print("  ❌ Phone must be on SAME WiFi network as your computer")
    print("  ❌ Web server MUST be running (python web_server.py)")
    print("  ❌ QR code contains: http://{local_ip}:5000")
    print("  ❌ If not working: check WiFi, firewall, or port 5000")
    
    print("\n🔧 TESTING:")
    print("─" * 70)
    print("  Desktop test: Open browser, go to http://localhost:5000")
    print("  Phone test:   Open browser, go to http://{local_ip}:5000")
    
    print("\n" + "█"*70 + "\n")


if __name__ == "__main__":
    show_quick_start()
