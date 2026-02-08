# Configuration file for Smart Ordering System

# Application Settings
APP_NAME = "Classroom Smart Ordering System"
APP_VERSION = "1.0.0"
DEBUG_MODE = True

# Database Configuration
DATABASE_PATH = "data/ordering_system.db"
DATABASE_BACKUP_PATH = "data/backups/"

# QR Code Configuration
QR_CODE_DIR = "data/qr_codes"
QR_CODE_SIZE = 10
QR_CODE_BORDER = 2
QR_ERROR_CORRECTION = "L"  # L, M, Q, H

# Camera Configuration
CAMERA_INDEX = 0  # Default camera
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# UI Configuration
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
APP_BG_COLOR = "lightblue"
THEME = "default"

# Order Configuration
ORDER_STATUS = ["pending", "confirmed", "preparing", "ready", "delivered", "cancelled"]
DEFAULT_ORDER_STATUS = "pending"

# Currency
CURRENCY_SYMBOL = "₹"
CURRENCY_CODE = "INR"

# Timezone
TIMEZONE = "Asia/Kolkata"

# Logging
LOG_FILE = "logs/app.log"
LOG_LEVEL = "INFO"

# Admin Settings
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# Feature Flags
ENABLE_QR_SCANNING = True
ENABLE_NOTIFICATIONS = False
ENABLE_PAYMENT = False
ENABLE_ANALYTICS = True
ENABLE_API = False

# API Configuration (if enabled)
API_HOST = "localhost"
API_PORT = 5000
API_DEBUG = True

# Sample Data
SAMPLE_CATEGORIES = [
    "VEGETARIAN", 
    "NON_VEGETARIAN",
    "EGG ITEMS",
    "Beverages",
    "Snacks"
    
]
 #COLLEGE MENU DETAILS
 COLLEGE_MENU = {
    "SNACKS": [
        {"id": "SNK001", "name": "Samosa", "price": 20, "available": True},
        {"id": "SNK002", "name": "Pakora", "price": 30, "available": True}
    ],
    "MEALS": [
        {"id": "MEAL001", "name": "Biryani", "price": 60, "available": True}
    ]
}

# Email Configuration (optional)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "noreply@school.com"
SENDER_PASSWORD = ""

# Notification Settings
NOTIFY_ORDER_READY = True
NOTIFY_ORDER_DELAY = True
NOTIFY_ADMIN_ORDER = True

# Performance
MAX_DB_CONNECTIONS = 5
CACHE_ENABLED = True
CACHE_TTL = 3600  # seconds

# Security
HASH_ALGORITHM = "sha256"
PASSWORD_MIN_LENGTH = 6
SESSION_TIMEOUT = 1800  # 30 minutes
