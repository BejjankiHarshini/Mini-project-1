# 📋 COLLEGE MENU CUSTOMIZATION GUIDE

## Where to Add Your College Menu

Your college's menu is stored in a dedicated configuration file that's easy to customize without touching the main code.

### Location
```
c:\Users\bejja\Mini project 1\QR_Smart_Ordering\config\menu_config.py
```

## Quick Start - Adding Your Menu Items

### 1. **Edit the Configuration File**

Open `config/menu_config.py` in any text editor (VSCode, Notepad++, or even Notepad)

### 2. **Menu Structure**

The menu is organized by categories:

```python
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
        # More items...
    ],
    
    "MAIN_COURSE": [
        # Items here
    ],
    
    "BEVERAGES": [
        # Items here
    ],
    
    # Add more categories as needed
}
```

## How to Add Menu Items

### Step 1: Add a New Item to a Category

```python
{
    "id": "SNK006",                    # Unique ID for the item
    "name": "Pakora",                  # Item name (what students see)
    "description": "Crispy vegetable", # Description
    "price": 30,                       # Price in ₹
    "available": True,                 # Availability (True/False)
    "image": "data/images/pakora.png"  # Image path (optional)
}
```

### Step 2: Create New Categories

If you need a new category, add it like this:

```python
COLLEGE_MENU = {
    # ... existing categories ...
    
    "BREAKFAST": [
        {
            "id": "BRKF001",
            "name": "Paratha",
            "description": "Buttered paratha with pickle",
            "price": 40,
            "available": True
        },
        {
            "id": "BRKF002",
            "name": "Puri Bhaji",
            "description": "Puri with spicy potato curry",
            "price": 35,
            "available": True
        }
    ]
}
```

## Example: Customizing for Your College

### Original Menu:
```python
"SNACKS": [
    {
        "id": "SNK001",
        "name": "Samosa",
        "description": "Crispy potato samosa",
        "price": 20,
        "available": True
    }
]
```

### Modified Menu (Your College):
```python
"SNACKS": [
    {
        "id": "SNK001",
        "name": "Onion Pakora",
        "description": "Hot crispy onion pakora",
        "price": 25,
        "available": True
    },
    {
        "id": "SNK002",
        "name": "Aloo Papad",
        "description": "Crispy potato papad",
        "price": 15,
        "available": True
    },
    {
        "id": "SNK003",
        "name": "Veg Spring Roll",
        "description": "Fresh vegetable spring roll",
        "price": 30,
        "available": True
    }
]
```

## Payment Methods

Default payment method is already set to **Cash on Delivery**

To add more payment methods or change default:

```python
PAYMENT_METHODS = {
    "CASH_ON_DELIVERY": {
        "name": "Cash on Delivery",
        "code": "COD",
        "enabled": True,
        "default": True,              # This is default
        "description": "Pay when order is ready"
    },
    "PREPAID": {
        "name": "Prepaid",
        "code": "PREPAID",
        "enabled": True,
        "default": False,
        "description": "Pay online before order"
    },
    # Add more methods here if needed
}
```

## Token Number Format

The system automatically generates tokens like: **TOK-070226-0001**

Format: `PREFIX-DDMMYY-COUNTER`

To customize:

```python
TOKEN_NUMBER_PREFIX = "TOK"  # Change to "T", "CANTEEN", etc.
TOKEN_RESET_DAILY = True     # Reset counter every day
```

## College Information

Update your college details at the bottom of the file:

```python
COLLEGE_NAME = "Your College Name"
COLLEGE_LOCATION = "Your College Address"
COLLEGE_PHONE = "Contact Number"
CANTEEN_HOURS = "9:00 AM - 6:00 PM"
```

## Hiding/Showing Items

To hide an item temporarily (without deleting it):

```python
{
    "id": "SNK001",
    "name": "Samosa",
    "description": "Crispy potato samosa",
    "price": 20,
    "available": False  # ← Change to False to hide
}
```

Set back to `True` to show again.

## Common Tasks

### Add a New Item Type

1. Open `config/menu_config.py`
2. Find the category section
3. Add a new item dictionary inside the category list
4. Save the file
5. Run `python main.py` - menu will auto-load

### Change Item Price

1. Find the item in `menu_config.py`
2. Change the `"price"` value
3. Save and run again

### Add New Category

1. Add a new key to `COLLEGE_MENU` dictionary
2. Add items to it
3. Save and run

Example:
```python
COLLEGE_MENU = {
    # ... existing ...
    "SPECIAL_MEALS": [
        {
            "id": "SPEC001",
            "name": "Thali Special",
            "description": "All-in-one meal combo",
            "price": 100,
            "available": True
        }
    ]
}
```

## Items ID Naming Convention

Use these prefixes to keep IDs organized:

- **SNK** = Snacks (SNK001, SNK002, etc.)
- **MAIN** = Main Course (MAIN001, MAIN002, etc.)
- **BEV** = Beverages (BEV001, BEV002, etc.)
- **DES** = Desserts (DES001, DES002, etc.)
- **SPEC** = Special Meals (SPEC001, etc.)
- **BRKF** = Breakfast (BRKF001, etc.)

## How the Menu is Used

When a student runs the application:

1. **On Startup**: Menu auto-loads from `menu_config.py`
2. **QR Scanning**: When they scan a QR code, it shows the item from this menu
3. **Category View**: Categories are automatically created from your menu structure
4. **Cart**: Students add items from this menu to their cart
5. **Order**: Order is saved with prices from this menu

## Updating Menu After First Run

The menu can be updated at any time:

1. Edit `config/menu_config.py`
2. Save the file
3. Restart the application (`python main.py`)
4. New/updated menu will load automatically

No database reset needed!

## Database Integration

The menu from `menu_config.py` is automatically:
- ✅ Loaded into SQLite database on startup
- ✅ Used to generate QR codes
- ✅ Displayed in student dashboard
- ✅ Used for order calculations

## Troubleshooting

### Menu not showing in application?
- Check `config/menu_config.py` for syntax errors
- Make sure all items have required fields: `id`, `name`, `price`
- Check that Python file is properly formatted (no extra commas)

### Old menu still showing?
- Delete `data/ordering_system.db`
- Restart application
- New menu will load

### QR codes not generated?
- Run: `python main.py`
- Click "Generate QR Codes"
- QR codes will be created for current menu items

## Example: Complete College Menu

```python
COLLEGE_MENU = {
    "SNACKS": [
        {
            "id": "SNK001",
            "name": "Samosa",
            "description": "Golden samosa pair",
            "price": 20,
            "available": True
        },
        {
            "id": "SNK002",
            "name": "Pakora",
            "description": "Mixed vegetable pakora",
            "price": 30,
            "available": True
        }
    ],
    
    "MEALS": [
        {
            "id": "MEAL001",
            "name": "Lunch Combo",
            "description": "Rice, dal, veg, chapati",
            "price": 60,
            "available": True
        }
    ],
    
    "DRINKS": [
        {
            "id": "DRK001",
            "name": "Chai",
            "description": "Hot cup of tea",
            "price": 15,
            "available": True
        }
    ]
}
```

---

## ✅ Next Steps

1. **Edit** `config/menu_config.py` with your college menu
2. **Save** the file
3. **Run** `python main.py`
4. **Test** by scanning QR or ordering through dashboard

**Your custom menu is now live! 🎉**
