#!/usr/bin/env python3
"""
Verify that your QR code setup is working correctly
Tests server accessibility and QR code URLs
"""

import socket
import requests
import sys
import os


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
        print(f"[ERROR] Could not get local IP: {e}")
        return None


def test_server_access(ip, port=5000):
    """Test if the server is accessible"""
    url = f"http://{ip}:{port}"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return True, "Server is accessible ✓"
        else:
            return False, f"Server returned status code {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "Cannot connect to server (make sure it's running)"
    except requests.exceptions.Timeout:
        return False, "Server connection timed out"
    except Exception as e:
        return False, str(e)


def main():
    print("\n" + "="*70)
    print("QR CODE SETUP VERIFICATION")
    print("="*70 + "\n")
    
    # Step 1: Get local IP
    print("[STEP 1] Detecting local IP address...")
    local_ip = get_local_ip()
    if not local_ip:
        print("[ERROR] Could not detect local IP address")
        print("[HELP] Make sure you're connected to a network")
        return
    
    print(f"[SUCCESS] Local IP: {local_ip}")
    
    # Step 2: Test localhost access
    print("\n[STEP 2] Testing localhost access...")
    success, msg = test_server_access("localhost")
    if success:
        print(f"[✓] Localhost: {msg}")
    else:
        print(f"[✗] Localhost: {msg}")
    
    # Step 3: Test local IP access
    print("\n[STEP 3] Testing local IP access...")
    success, msg = test_server_access(local_ip)
    if success:
        print(f"[✓] Local IP ({local_ip}): {msg}")
        print(f"\n[SUCCESS] Your QR codes should work!")
        print(f"[INFO] QR codes will link to: http://{local_ip}:5000")
    else:
        print(f"[✗] Local IP ({local_ip}): {msg}")
        print(f"\n[ERROR] QR codes might not work!")
        print(f"[HELP] Make sure:")
        print(f"  1. Web server is running: python web_server.py")
        print(f"  2. Server is listening on port 5000")
        print(f"  3. Your firewall isn't blocking port 5000")
        return
    
    # Step 4: Check QR codes directory
    print("\n[STEP 4] Checking QR codes...")
    qr_dir = "data/qr_codes"
    if os.path.exists(qr_dir):
        qr_files = [f for f in os.listdir(qr_dir) if f.endswith('.png')]
        print(f"[✓] Found {len(qr_files)} QR code files")
        if qr_files:
            print(f"[INFO] Sample: {qr_files[0]}")
    else:
        print(f"[✗] QR codes directory not found")
        print(f"[HELP] Generate QR codes: python generate_qr_codes.py")
    
    # Step 5: Summary
    print("\n" + "="*70)
    print("SETUP SUMMARY:")
    print("="*70)
    print(f"Server URL:  http://{local_ip}:5000")
    print(f"QR Codes in: data/qr_codes/")
    print(f"\n✓ Your setup is ready!")
    print(f"\nTo use:")
    print(f"  1. Run: python web_server.py")
    print(f"  2. Scan QR codes with your phone")
    print(f"  3. Website opens automatically")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
