import qrcode
import os
from PIL import Image
import socket

class QRCodeGenerator:
    """Generate QR codes for menu items"""
    
    def __init__(self, qr_size=10, border=2, base_url=None):
        self.qr_size = qr_size
        self.border = border
        self.qr_dir = "data/qr_codes"
        self.base_url = base_url or self.get_server_url()
        
        # Create directory if it doesn't exist
        os.makedirs(self.qr_dir, exist_ok=True)
    
    @staticmethod
    def get_server_url():
        s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            ip=s.getsockname()[0]
        finally:
            s.close()
        return f"http://{ip}:5000"
    
    def generate_qr_code(self, item_id, item_name, item_data):
        """
        Generate QR code for an item that opens the website
        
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
            
            # Create URL to the website homepage (user will see the menu and order)
            qr_url = f"{self.base_url}/?item_id={item_id}"
            print(f"[INFO] QR Code URL: {qr_url}")
            
            # Data to encode - now a proper URL
            qr_data = qr_url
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
        print(f"\n[INFO] Generating QR codes using base URL: {self.base_url}")
        qr_paths = []
        for item in items_list:
            path = self.generate_qr_code(
                item.get('id'),
                item.get('name'),
                item
            )
            if path:
                qr_paths.append(path)
        
        print(f"[SUCCESS] Generated {len(qr_paths)} QR codes")
        return qr_paths
    
    def get_qr_path(self, item_id, item_name):
        """Get path to QR code for an item"""
        return os.path.join(self.qr_dir, f"QR_{item_id}_{item_name.replace(' ', '_')}.png")
    import os  # Make sure this is at the top of the file

    def generate_qr_code(self, endpoint, item_name="MainMenu", item_data=""):
        # 1. Define the directory path
        import qrcode 
        import os
        qr_directory = "data/qr_codes"
        
        # 2. Check if the directory exists; if not, create it
        if not os.path.exists(qr_directory):
            os.makedirs(qr_directory)
        qr_content=item_data if item_data else f"http://192.168.1.42:5000{endpoint}"
        qr = qrcode.QRCode(version=1, box_size=10,border=5)
        qr.add_data(qr_content)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # ... (your existing QR generation code) ...

        # 3. Save the image
        file_path = os.path.join(qr_directory, f"QR_{item_name}.png")
        img.save(file_path)
        print(f"[SUCCESS] QR code generated and saved to: {file_path}")
        return file_path