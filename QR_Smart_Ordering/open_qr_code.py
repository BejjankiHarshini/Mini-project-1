#!/usr/bin/env python3
"""
Quick script to open the QR code image
"""

import os
import subprocess
import sys

def open_qr_code():
    qr_path = r"data\qr_codes\MAIN_QR_CODE.png"
    
    # Check if file exists
    if not os.path.exists(qr_path):
        print(f"❌ QR code not found at: {qr_path}")
        print(f"Creating it now...")
        subprocess.run([sys.executable, "create_master_qr.py"])
        return
    
    print(f"✅ Opening QR code: {qr_path}")
    print(f"📍 Full path: {os.path.abspath(qr_path)}")
    
    try:
        # Open with default image viewer
        os.startfile(os.path.abspath(qr_path))
        print("✅ QR code opened in default image viewer")
    except Exception as e:
        print(f"❌ Error opening file: {e}")
        print(f"Try opening manually: {os.path.abspath(qr_path)}")

if __name__ == "__main__":
    open_qr_code()
