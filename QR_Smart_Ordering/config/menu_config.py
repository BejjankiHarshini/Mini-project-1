# College Canteen Menu Configuration
# This file contains your college's menu items
# You can easily add, remove, or modify items here

COLLEGE_MENU = {
    "SNACKS": [
        {
            "id": "SNK001",
            "name": "Samosa",
            "description": "Crispy potato samosa with mint chutney",
            "price": 20,
            "available": True,
            "image": "data/images/samosa.png"
        },
        {
            "id": "SNK002",
            "name": "Aloo Tikki",
            "description": "Golden fried potato tikki",
            "price": 25,
            "available": True,
            "image": "data/images/alootikki.png"
        },
        {
            "id": "SNK003",
            "name": "Pakora",
            "description": "Crispy vegetable pakora",
            "price": 30,
            "available": True,
            "image": "data/images/pakora.png"
        },
        {
            "id": "SNK004",
            "name": "Sandwich",
            "description": "Fresh vegetable sandwich",
            "price": 35,
            "available": True,
            "image": "data/images/sandwich.png"
        },
        {
            "id": "SNK005",
            "name": "Momos",
            "description": "Steamed momos with sauce",
            "price": 40,
            "available": True,
            "image": "data/images/momos.png"
        }
    ],
    
    "MAIN_COURSE": [
        {
            "id": "MAIN001",
            "name": "Dosa",
            "description": "Crispy dosa with sambar and chutney",
            "price": 50,
            "available": True,
            "image": "data/images/dosa.png"
        },
        {
            "id": "MAIN002",
            "name": "Idli",
            "description": "Soft steamed idli (3 pieces)",
            "price": 30,
            "available": True,
            "image": "data/images/idli.png"
        },
        {
            "id": "MAIN003",
            "name": "Biryani",
            "description": "Fragrant chicken or vegetable biryani",
            "price": 60,
            "available": True,
            "image": "data/images/biryani.png"
        },
        {
            "id": "MAIN004",
            "name": "Thali",
            "description": "Complete meal with rice, dal, vegetables",
            "price": 70,
            "available": True,
            "image": "data/images/thali.png"
        },
        {
            "id": "MAIN005",
            "name": "Chow Mein",
            "description": "Noodles with vegetables",
            "price": 55,
            "available": True,
            "image": "data/images/chowmein.png"
        }
    ],
    
    "BEVERAGES": [
        {
            "id": "BEV001",
            "name": "Chai",
            "description": "Hot Indian tea with milk and sugar",
            "price": 15,
            "available": True,
            "image": "data/images/chai.png"
        },
        {
            "id": "BEV002",
            "name": "Coffee",
            "description": "Fresh coffee with milk",
            "price": 20,
            "available": True,
            "image": "data/images/coffee.png"
        },
        {
            "id": "BEV003",
            "name": "Fresh Juice",
            "description": "Seasonal fresh fruit juice",
            "price": 30,
            "available": True,
            "image": "data/images/juice.png"
        },
        {
            "id": "BEV004",
            "name": "Milk Shake",
            "description": "Delicious milk shake in various flavors",
            "price": 40,
            "available": True,
            "image": "data/images/milkshake.png"
        },
        {
            "id": "BEV005",
            "name": "Cold Coffee",
            "description": "Chilled coffee with ice cream",
            "price": 45,
            "available": True,
            "image": "data/images/coldcoffee.png"
        }
    ],
    
    "DESSERTS": [
        {
            "id": "DES001",
            "name": "Gulab Jamun",
            "description": "Sweet milk solids in sugar syrup",
            "price": 25,
            "available": True,
            "image": "data/images/gulabjamun.png"
        },
        {
            "id": "DES002",
            "name": "Kheer",
            "description": "Rice pudding with dry fruits",
            "price": 35,
            "available": True,
            "image": "data/images/kheer.png"
        },
        {
            "id": "DES003",
            "name": "Ice Cream",
            "description": "Assorted flavors of ice cream",
            "price": 30,
            "available": True,
            "image": "data/images/icecream.png"
        },
        {
            "id": "DES004",
            "name": "Jalebi",
            "description": "Sweet spiral jalebi",
            "price": 20,
            "available": True,
            "image": "data/images/jalebi.png"
        }
    ]
}

# Payment Methods
PAYMENT_METHODS = {
    "CASH_ON_DELIVERY": {
        "name": "Cash on Delivery",
        "code": "COD",
        "enabled": True,
        "default": True,
        "description": "Pay when order is ready"
    },
    "PREPAID": {
        "name": "Prepaid",
        "code": "PREPAID",
        "enabled": True,
        "default": False,
        "description": "Pay online before order"
    }
}

# Default payment method
DEFAULT_PAYMENT_METHOD = "CASH_ON_DELIVERY"

# Order Status
ORDER_STATUSES = {
    "PENDING": {"name": "Pending", "code": "pending", "icon": "⏳"},
    "CONFIRMED": {"name": "Confirmed", "code": "confirmed", "icon": "✓"},
    "PREPARING": {"name": "Preparing", "code": "preparing", "icon": "👨‍🍳"},
    "READY": {"name": "Ready", "code": "ready", "icon": "🎉"},
    "COMPLETED": {"name": "Completed", "code": "completed", "icon": "✅"},
    "CANCELLED": {"name": "Cancelled", "code": "cancelled", "icon": "❌"}
}

# Token Number Settings
TOKEN_NUMBER_PREFIX = "TOK"  # Token number prefix (e.g., TOK001, TOK002)
TOKEN_RESET_DAILY = True     # Reset token counter every day

# College Details (Optional - for branding)
COLLEGE_NAME = "Your College Name"
COLLEGE_LOCATION = "College Address"
COLLEGE_PHONE = "Contact Number"
CANTEEN_HOURS = "9:00 AM - 6:00 PM"

# Tips for customizing the menu:
# 1. Add more items by copying the item dictionary structure
# 2. Change prices by modifying the "price" value
# 3. Set "available" to False to hide items temporarily
# 4. Change item names and descriptions
# 5. Add new categories by creating new sections like "SNACKS", "MAIN_COURSE", etc.
