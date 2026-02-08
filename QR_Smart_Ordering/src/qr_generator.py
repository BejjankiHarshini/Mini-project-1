"""
QR Code Generator with HTTP Links for Web-Based Ordering System
"""

import qrcode
import os
from datetime import datetime

class QRGenerator:
    """Generate QR codes with HTTP links for web ordering"""
    
    def __init__(self, output_folder="data/qr_codes", base_url="http://localhost:5000"):
        self.output_folder = output_folder
        self.base_url = base_url
        os.makedirs(output_folder, exist_ok=True)
    
    def generate_menu_qr(self, filename="menu_qr.png"):
        """Generate QR code linking to menu ordering page"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Add HTTP link to menu
        qr.add_data(self.base_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        filepath = os.path.join(self.output_folder, filename)
        img.save(filepath)
        
        print(f"[SUCCESS] Menu QR code generated: {filepath}")
        return filepath
    
    def generate_item_qr(self, item_name, item_id, filename=None):
        """Generate QR code for specific menu item"""
        if filename is None:
            filename = f"item_{item_id}_qr.png"
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Add HTTP link with item parameter (optional feature)
        link = f"{self.base_url}?item={item_id}"
        qr.add_data(link)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        filepath = os.path.join(self.output_folder, filename)
        img.save(filepath)
        
        print(f"[SUCCESS] Item QR code generated for {item_name}: {filepath}")
        return filepath
    
    def generate_batch_qr(self, items):
        """Generate QR codes for multiple items"""
        generated = []
        for item in items:
            item_id = item.get('item_id', item.get('id', ''))
            item_name = item.get('name', 'Unknown')
            filename = f"qr_{item_name.replace(' ', '_').lower()}.png"
            
            filepath = self.generate_item_qr(item_name, item_id, filename)
            generated.append({
                'item_id': item_id,
                'item_name': item_name,
                'qr_file': filepath,
                'qr_url': f"{self.base_url}/data/qr_codes/{os.path.basename(filepath)}"
            })
        
        return generated
    
    def generate_all_menu_qr(self, items):
        """
        Generate one main menu QR code and individual item codes
        Returns list of QR code information
        """
        qr_codes = []
        
        # Generate main menu QR code
        main_qr = self.generate_menu_qr()
        qr_codes.append({
            'type': 'menu',
            'name': 'Main Menu',
            'qr_file': main_qr,
            'qr_url': f"{self.base_url}/data/qr_codes/menu_qr.png",
            'link': self.base_url
        })
        
        # Generate item-specific QR codes
        for item in items:
            item_id = item.get('item_id', item.get('id', ''))
            item_name = item.get('name', 'Unknown')
            filename = f"qr_{item_name.replace(' ', '_').replace('(', '').replace(')', '').lower()}.png"
            
            try:
                filepath = self.generate_item_qr(item_name, item_id, filename)
                qr_codes.append({
                    'type': 'item',
                    'name': item_name,
                    'item_id': item_id,
                    'qr_file': filepath,
                    'qr_url': f"{self.base_url}/data/qr_codes/{os.path.basename(filepath)}",
                    'link': f"{self.base_url}?item={item_id}"
                })
            except Exception as e:
                print(f"✗ Error generating QR for {item_name}: {e}")
        
        return qr_codes
    
    def set_base_url(self, new_url):
        """Update base URL for generated QR codes"""
        self.base_url = new_url
        print(f"[INFO] Base URL updated to: {new_url}")
    
    def regenerate_with_new_url(self, items, new_url):
        """Regenerate all QR codes with new URL"""
        old_url = self.base_url
        self.set_base_url(new_url)
        
        # Clear old QR codes
        for file in os.listdir(self.output_folder):
            if file.endswith('.png'):
                os.remove(os.path.join(self.output_folder, file))
        
        # Generate new QR codes
        qr_codes = self.generate_all_menu_qr(items)
        print(f"[SUCCESS] Regenerated {len(qr_codes)} QR codes with new URL: {new_url}")
        
        return qr_codes


# Convenience function for quick QR generation
def generate_menu_qr_codes(db, output_folder="data/qr_codes", base_url="http://localhost:5000"):
    """
    Quick function to generate all menu QR codes
    
    Usage:
        from src.qr_generator import generate_menu_qr_codes
        items = db.get_all_menu_items()
        qr_codes = generate_menu_qr_codes(db, items=items)
    """
    from src.database.db_manager import Database
    
    if isinstance(db, Database):
        items = db.get_all_menu_items()
    else:
        items = db
    
    generator = QRGenerator(output_folder=output_folder, base_url=base_url)
    return generator.generate_all_menu_qr(items)
