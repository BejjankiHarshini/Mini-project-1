#!/usr/bin/env python3
"""
Quick QR code regeneration with network IP
"""
import sys
import os

os.chdir(r"c:\Users\bejja\Mini project 1\QR_Smart_Ordering")
sys.path.insert(0, '.')

from src.database.db_manager import Database
from src.qr_generator import QRGenerator

# Network IP
ip = "192.168.1.42"

print(f"Regenerating QR codes with IP: {ip}:5000")

db = Database()
items = db.get_all_menu_items()

generator = QRGenerator(base_url=f'http://{ip}:5000')
qr_codes = generator.generate_all_menu_qr(items)

print(f"\n✅ DONE! {len(qr_codes)} QR codes ready")
print(f"🌐 Mobile URL: http://{ip}:5000")
