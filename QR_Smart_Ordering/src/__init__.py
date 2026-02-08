# Main package init file
from src.database import Database
from src.order_system import OrderManager, MenuManager
from src.qr_module import QRCodeGenerator, QRCodeScanner
from src.ui import StudentUI, AdminUI

__version__ = "1.0.0"
__author__ = "School IT Team"
__description__ = "QR Code-Driven Smart Ordering Framework for Classroom Interaction"

__all__ = [
    'Database',
    'OrderManager',
    'MenuManager',
    'QRCodeGenerator',
    'QRCodeScanner',
    'StudentUI',
    'AdminUI'
]
