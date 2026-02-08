# 🎯 NEW FEATURES - PAYMENT & TOKEN GUIDE

## What's New?

Your QR Smart Ordering System now includes:

✅ **Payment Options** - Choose payment method at checkout
✅ **Token Numbers** - Automatic token generation for orders  
✅ **College Menu** - Easy-to-customize menu configuration
✅ **Enhanced Dashboard** - Better UI with payment selection

---

## 1️⃣ PAYMENT METHOD SYSTEM

### Default Payment: Cash on Delivery (COD)

When a student submits an order:
- Payment method is automatically set to **"Cash on Delivery"**
- Students can optionally choose other payment methods
- Payment status is tracked in database

### Available Payment Methods

```
1. 💰 Cash on Delivery (Default)
   └─ Student pays when order is ready
   
2. 💳 Online Prepaid
   └─ Student pays before order is placed
```

### How to Add More Payment Methods

Edit `config/menu_config.py`:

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
    },
    # Add your custom payment method here
    "CREDIT_CARD": {
        "name": "Credit Card",
        "code": "CC",
        "enabled": True,
        "default": False,
        "description": "Pay with campus card"
    }
}
```

---

## 2️⃣ TOKEN NUMBER SYSTEM

### What is a Token Number?

A unique identifier given to each order. Students use it to:
- Track their order
- Collect food when ready
- Reference order status

### Token Format

```
TOK-070226-0001
│   │  │  │  │
│   │  │  │  └─ Counter (resets daily)
│   │  │  └───── Year (26 = 2026)
│   │  └──────── Month (02 = Feb)
│   └─────────── Date (07 = 7th)
└──────────────── Prefix
```

### How Token Numbers Work

1. **Student places order** → System generates token
2. **Order submitted** → Token saved in database
3. **Token displayed** → Shown on screen (e.g., "TOK-070226-0001")
4. **Order ready** → Staff calls token number
5. **Student collects** → Shows token to staff

### Customizing Token Format

In `config/menu_config.py`:

```python
# Token Prefix (change from "TOK" to something else)
TOKEN_NUMBER_PREFIX = "TOK"      # TOK-070226-0001
# or
TOKEN_NUMBER_PREFIX = "CANTEEN"  # CANTEEN-070226-0001
# or
TOKEN_NUMBER_PREFIX = "T"        # T-070226-0001

# Reset behavior
TOKEN_RESET_DAILY = True  # Counter resets every day
```

### Example Token Numbers Generated

```
Day 1 (Feb 7, 2026):
  TOK-070226-0001 (First order)
  TOK-070226-0002 (Second order)
  TOK-070226-0003 (Third order)
  ...

Day 2 (Feb 8, 2026):
  TOK-080226-0001 (Counter resets!)
  TOK-080226-0002
  ...
```

---

## 3️⃣ COLLEGE MENU SYSTEM

### Where to Add Menu Items

File: `config/menu_config.py`

This is the **ONE PLACE** to manage all your college canteen menu items.

### Menu Structure

```python
COLLEGE_MENU = {
    "CATEGORY_NAME": [
        {
            "id": "UNIQUE_ID",
            "name": "Item Name",
            "description": "Item description",
            "price": 50,
            "available": True
        },
        # More items...
    ]
}
```

### Adding Your Items

**Step 1:** Open `config/menu_config.py`

**Step 2:** Find the category section

**Step 3:** Add your item:

```python
"SNACKS": [
    {
        "id": "SNK001",
        "name": "Your Item Name",
        "description": "Your item description",
        "price": 25,  # Price in rupees
        "available": True
    }
]
```

**Step 4:** Save file and run: `python main.py`

### Example Menu

```python
COLLEGE_MENU = {
    "BREAKFAST": [
        {"id": "BRK001", "name": "Paratha", "description": "Buttered paratha", "price": 40, "available": True},
        {"id": "BRK002", "name": "Poha", "description": "Breakfast poha", "price": 30, "available": True}
    ],
    
    "LUNCH": [
        {"id": "LUN001", "name": "Thali", "description": "Complete meal", "price": 70, "available": True},
        {"id": "LUN002", "name": "Biryani", "description": "Fragrant biryani", "price": 60, "available": True}
    ],
    
    "SNACKS": [
        {"id": "SNK001", "name": "Samosa", "description": "Golden samosa", "price": 20, "available": True},
        {"id": "SNK002", "name": "Pakora", "description": "Vegetable pakora", "price": 30, "available": True}
    ],
    
    "BEVERAGES": [
        {"id": "BEV001", "name": "Chai", "description": "Hot tea", "price": 15, "available": True},
        {"id": "BEV002", "name": "Coffee", "description": "Fresh coffee", "price": 20, "available": True}
    ]
}
```

### Quick Menu Operations

**Hide an item (without deleting):**
```python
"available": False  # Changes to True to show again
```

**Change price:**
```python
"price": 50  # Just change the number
```

**Add new category:**
```python
"YOUR_CATEGORY": [
    # Add items here
]
```

---

## 4️⃣ ENHANCED STUDENT DASHBOARD

### What Students See

When a student opens the ordering interface, they now see:

```
┌─────────────────────────────────────────┐
│  🍔 College Canteen Smart Ordering      │
├──────────────────┬──────────────────────┤
│ Menu Categories  │  Cart Summary        │
│ [Select Category]│  Payment Method:     │
│  • Snacks       │  ○ Cash on Delivery  │
│  • Meals        │  ○ Online Prepaid    │
│  • Beverages    │                      │
│                 │  Subtotal: ₹XXX      │
│ Items List:     │  Total: ₹XXX         │
│ • Item 1 - ₹XX │                      │
│ • Item 2 - ₹XX │  [SUBMIT ORDER]       │
│                 │  🎟️ TOK-070226-0001   │
└─────────────────┴──────────────────────┘
```

### Student Workflow

1. **Enter Student ID** (e.g., STU001)
2. **Click "Start New Order"**
3. **Browse Menu** by category
4. **Add Items** to cart with quantity
5. **Select Payment Method** (default: Cash on Delivery)
6. **Submit Order**
7. **Receive Token Number** for order tracking

---

## 5️⃣ DATABASE CHANGES

### New Fields in Orders Table

```sql
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    student_id TEXT,
    token_number TEXT UNIQUE,      -- ← NEW
    status TEXT,
    total_price REAL,
    payment_method TEXT,            -- ← NEW
    payment_status TEXT,            -- ← NEW
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
```

### Order Information Stored

Each order now includes:
- ✅ Token Number (e.g., TOK-070226-0001)
- ✅ Payment Method (Cash on Delivery / Prepaid)
- ✅ Payment Status (pending / completed / failed)

---

## 6️⃣ ADMIN DASHBOARD UPDATES

Admins can now:

✅ View **token numbers** for all orders
✅ See **payment method** selected by students
✅ Track **payment status** of each order
✅ Filter orders by **payment method**

---

## 7️⃣ USING QR CODES WITH NEW MENU

### QR Code Workflow

1. **Admin generates QR codes** for menu items
2. **Student scans QR code** → Item auto-added to cart
3. **Order reflected** from college menu (menu_config.py)
4. **Token generated** when order submitted
5. **Payment option** shown before order finalized

### Generating QR Codes

Run: `python main.py`
→ Click "Generate QR Codes" button
→ QR codes created in `data/qr_codes/`

Each QR code encodes:
```
ITEM_ID:SNK001|NAME:Samosa|PRICE:20
```

---

## 8️⃣ CONFIGURATION SUMMARY

### File Locations

| What | Where |
|------|-------|
| Menu items | `config/menu_config.py` |
| Payment methods | `config/menu_config.py` |
| Token settings | `config/menu_config.py` |
| College info | `config/menu_config.py` |
| Database | `data/ordering_system.db` |
| QR codes | `data/qr_codes/` |

### Key Configuration Lines

In `config/menu_config.py`:

```python
# 1. Your menu
COLLEGE_MENU = { ... }

# 2. Payment methods
PAYMENT_METHODS = { ... }

# 3. Default payment
DEFAULT_PAYMENT_METHOD = "CASH_ON_DELIVERY"

# 4. Token settings
TOKEN_NUMBER_PREFIX = "TOK"
TOKEN_RESET_DAILY = True

# 5. College info
COLLEGE_NAME = "Your College"
COLLEGE_LOCATION = "Address"
COLLEGE_PHONE = "Phone"
```

---

## ✅ QUICK CHECKLIST

- [ ] Edit `config/menu_config.py` with your college menu
- [ ] Update payment methods if needed
- [ ] Customize token prefix if desired
- [ ] Update college information
- [ ] Run `python main.py`
- [ ] Test student ordering workflow
- [ ] Generate QR codes
- [ ] Verify tokens are generated

---

## 🚀 NEXT STEPS

1. **Customize Menu**: Edit `config/menu_config.py`
2. **Run Application**: `python main.py`
3. **Test Ordering**: Place test orders
4. **Check Token**: Verify token numbers in orders
5. **Verify Payment**: Check payment method is saved

See **MENU_CUSTOMIZATION_GUIDE.md** for detailed menu editing instructions!
