# 📖 IMPLEMENTATION GUIDE - STEP BY STEP

## Your Custom College Menu & Payment System

Complete guide to get everything working with your college's menu.

---

## STEP 1: Prepare Your Menu Information

Before editing the code, gather this information:

```
[ ] College Name: ________________
[ ] Canteen Location: ________________
[ ] Contact Number: ________________
[ ] Canteen Hours: ________________

Menu Categories (What types of food?):
[ ] Category 1: ________________
[ ] Category 2: ________________
[ ] Category 3: ________________
[ ] Category 4: ________________

For each item, gather:
- Item Name
- Description (2-3 lines)
- Price (in ₹)
```

---

## STEP 2: Add Your College Menu

### 2.1 Open the Menu File

Location: `config/menu_config.py`

How to open:
```
Right-click on file → Open with → Notepad / VSCode / Any text editor
```

### 2.2 Understand the Structure

The file has this structure:

```python
COLLEGE_MENU = {
    "CATEGORY_NAME": [
        {
            "id": "UNIQUE_ID",
            "name": "Item Name",
            "description": "Short description",
            "price": 50,
            "available": True
        },
        # More items...
    ]
}
```

### 2.3 Replace Sample Menu

**BEFORE (Sample):**
```python
"SNACKS": [
    {
        "id": "SNK001",
        "name": "Samosa",
        "description": "Crispy potato samosa with mint chutney",
        "price": 20,
        "available": True
    }
]
```

**AFTER (Your College):**
```python
"SNACKS": [
    {
        "id": "SNK001",
        "name": "Veg Pakora",
        "description": "Crispy mixed vegetable pakora",
        "price": 25,
        "available": True
    },
    {
        "id": "SNK002",
        "name": "Paneer Tikka",
        "description": "Grilled paneer pieces",
        "price": 40,
        "available": True
    }
]
```

### 2.4 Key Rules

✅ DO:
- Copy the exact format shown
- Use unique IDs for each item (SNK001, SNK002, etc.)
- Use real prices
- Keep `"available": True` for items in menu

❌ DON'T:
- Add extra commas
- Use special characters in names
- Leave fields blank
- Change field names

### 2.5 Add Your Items

Replace each category section with your items:

```python
COLLEGE_MENU = {
    "BREAKFAST": [
        {"id": "BRK001", "name": "Paratha", "description": "Buttered paratha", "price": 40, "available": True},
        {"id": "BRK002", "name": "Idli", "description": "Steamed idli", "price": 30, "available": True}
    ],
    
    "LUNCH": [
        {"id": "LUN001", "name": "Biryani", "description": "Fragrant rice biryani", "price": 60, "available": True},
        {"id": "LUN002", "name": "Dosa", "description": "Crispy dosa", "price": 50, "available": True}
    ],
    
    "SNACKS": [
        {"id": "SNK001", "name": "Samosa", "description": "Hot samosa pair", "price": 20, "available": True},
        {"id": "SNK002", "name": "Pakora", "description": "Vegetable pakora", "price": 30, "available": True}
    ],
    
    "BEVERAGES": [
        {"id": "BEV001", "name": "Chai", "description": "Hot tea", "price": 15, "available": True},
        {"id": "BEV002", "name": "Coffee", "description": "Fresh coffee", "price": 20, "available": True}
    ]
}
```

### 2.6 Update College Information

Scroll down in the file and update:

```python
# College Details
COLLEGE_NAME = "Your College Name"
COLLEGE_LOCATION = "College Address"
COLLEGE_PHONE = "Contact Number"
CANTEEN_HOURS = "9:00 AM - 6:00 PM"
```

### 2.7 Save the File

- Press `Ctrl + S`
- Close the editor

---

## STEP 3: Configure Payment Methods

In the same file (`config/menu_config.py`), find:

```python
PAYMENT_METHODS = { ... }
```

### Default is Already Set

✅ **Cash on Delivery** is already set as default

You can optionally add more methods:

```python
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
    # Your custom payment methods here
}
```

---

## STEP 4: Configure Token Numbers

Still in `config/menu_config.py`, find:

```python
TOKEN_NUMBER_PREFIX = "TOK"
TOKEN_RESET_DAILY = True
```

### Customize if Desired

Change token prefix:
```python
TOKEN_NUMBER_PREFIX = "TOK"         # TOK-070226-0001
# or
TOKEN_NUMBER_PREFIX = "CANTEEN"     # CANTEEN-070226-0001
# or
TOKEN_NUMBER_PREFIX = "T"           # T-070226-0001
```

Keep daily reset:
```python
TOKEN_RESET_DAILY = True  # Counter resets every day
```

---

## STEP 5: Verify the File

Before running, check for common mistakes:

```python
# ✅ CORRECT:
{
    "id": "SNK001",
    "name": "Samosa",
    "price": 20,
    "available": True
}

# ❌ WRONG (missing comma):
{
    "id": "SNK001"
    "name": "Samosa",  ← Error here!
    "price": 20
}

# ❌ WRONG (extra comma):
{
    "id": "SNK001",
    "name": "Samosa",
    "price": 20,  ← Extra comma!
}
```

---

## STEP 6: Initialize Database

Before running the app for the first time with new menu:

```bash
cd "c:\Users\bejja\Mini project 1\QR_Smart_Ordering"

# Delete old database (optional, but recommended)
del data\ordering_system.db

# Run app - it will create new database with your menu
python main.py
```

The app will:
1. Create new database
2. Load your menu from `config/menu_config.py`
3. Create all tables
4. Ready for students to order!

---

## STEP 7: Run and Test

### 7.1 Launch Application

```bash
python main.py
```

You should see:
```
🚀 Initializing Smart Ordering System...
📋 AVAILABLE MENU ITEMS:
------------------------------------------------------------

Your Category:
   • Your Item 1 - ₹XX
   • Your Item 2 - ₹XX

...

🎯 Launching GUI Application...
```

### 7.2 Test Student Ordering

1. Click "👤 Student Dashboard"
2. Enter Student ID (e.g., STU001)
3. Click "🔄 Start New Order"
4. Select Category
5. Click on item
6. Enter quantity
7. Click "➕ Add to Cart"
8. View payment option (should show "Cash on Delivery")
9. Click "✅ SUBMIT ORDER"
10. **Check if token appears!** (e.g., "🎟️ TOK-070226-0001")

### 7.3 Verify in Database

Admin can:
1. Click "⚙️ Admin Dashboard"
2. Login with `admin / admin123`
3. Go to "Orders" tab
4. Check if token number is shown
5. Verify payment method is saved

---

## STEP 8: Generate QR Codes

1. Run: `python main.py`
2. Click "🔲 Generate QR Codes"
3. QR codes generated in `data/qr_codes/`
4. Each QR encodes item from your menu

To test QR:
1. Print or display QR code on screen
2. Use student dashboard
3. System can scan to add items

---

## STEP 9: Troubleshooting

### Problem: Menu not showing

**Solution:**
- Check `config/menu_config.py` for syntax errors
- Ensure all items have: `id`, `name`, `price`, `available`
- Restart app
- Delete `data/ordering_system.db` and retry

### Problem: Students not seeing token

**Solution:**
- Check if order was submitted successfully
- Verify database table has `token_number` column
- Try new order again

### Problem: Payment method not showing

**Solution:**
- Restart application
- Check `config/menu_config.py` is saved
- Verify `PAYMENT_METHODS` dictionary

### Problem: Old menu still showing

**Solution:**
```bash
# Delete old database
del data\ordering_system.db

# Run app again
python main.py
```

---

## STEP 10: Production Ready Checklist

- [ ] Menu updated with college items
- [ ] All prices correct
- [ ] College information filled
- [ ] Database deleted and recreated
- [ ] App runs without errors
- [ ] Student can place order
- [ ] Token generated and displayed
- [ ] Payment method shows correctly
- [ ] Admin can see token in orders
- [ ] QR codes generated
- [ ] QR scanning works

---

## Quick Reference

### File to Edit
```
config/menu_config.py
```

### What to Edit
```python
# 1. College menu
COLLEGE_MENU = { ... }

# 2. Payment methods (optional)
PAYMENT_METHODS = { ... }

# 3. Token settings (optional)
TOKEN_NUMBER_PREFIX = "TOK"

# 4. College info
COLLEGE_NAME = "Your Name"
COLLEGE_LOCATION = "Your Location"
```

### How to Run
```bash
# Initialize
del data\ordering_system.db
python main.py

# Or just
python main.py
```

### What Students See
```
1. Select student ID
2. Start order
3. Browse menu by category
4. Add items
5. Submit order
6. ✅ See token number!
```

---

## Success Indicators

✅ **You're ready when:**
1. Your menu items appear in student dashboard
2. Student can add items from your menu
3. Payment method defaults to "Cash on Delivery"
4. Token appears after order submission
5. Admin can see token in order list
6. QR codes generated for your items

---

## Support

If stuck, check:
1. `MENU_CUSTOMIZATION_GUIDE.md` - Menu help
2. `PAYMENT_TOKEN_GUIDE.md` - Payment/token help
3. `USAGE_GUIDE.md` - General usage
4. Verify `config/menu_config.py` is properly saved

---

## 🎉 You're All Set!

Your college now has:
✅ Custom menu system
✅ Payment tracking
✅ Token number generation
✅ QR code support
✅ Complete order management

**Ready to serve students! 🍔**
