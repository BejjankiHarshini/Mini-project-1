import qrcode
import os
from PIL import Image

class QRCodeGenerator:
    """Generate QR codes for menu items"""
    
    def __init__(self, qr_size=10, border=2):
        self.qr_size = qr_size
        self.border = border
        self.qr_dir = "data/qr_codes"
        
        # Create directory if it doesn't exist
        os.makedirs(self.qr_dir, exist_ok=True)
    
    def generate_qr_code(self, item_id, item_name, item_data):
        """
        Generate QR code for an item
        
        Args:
            item_id: Unique identifier for the item
            item_name: Name of the menu item
            item_data: Dictionary with item details (price, description, etc.)
        
        Returns:
            Path to generated QR code image
        """
        try:
            # Create QR code instance
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=self.qr_size,
                border=self.border,
            )
            
            # Data to encode
            qr_data = f"ITEM_ID:{item_id}|NAME:{item_name}|PRICE:{item_data.get('price', 0)}"
            qr.add_data(qr_data)
            qr.make(fit=True)
            
            # Create image
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Save QR code
            qr_path = os.path.join(self.qr_dir, f"QR_{item_id}_{item_name.replace(' ', '_')}.png")
            img.save(qr_path)
            
            print(f"✓ QR Code generated: {qr_path}")
            return qr_path
            
        except Exception as e:
            print(f"✗ Error generating QR code: {e}")
            return None
    
    def generate_batch_qr_codes(self, items_list):
        """
        Generate QR codes for multiple items
        
        Args:
            items_list: List of dictionaries with item details
        
        Returns:
            List of generated QR code paths
        """
        qr_paths = []
        for item in items_list:
            path = self.generate_qr_code(
                item.get('id'),
                item.get('name'),
                item
            )
            if path:
                qr_paths.append(path)
        
        return qr_paths
    
    def get_qr_path(self, item_id, item_name):
        """Get path to QR code for an item"""
        return os.path.join(self.qr_dir, f"QR_{item_id}_{item_name.replace(' ', '_')}.png")
