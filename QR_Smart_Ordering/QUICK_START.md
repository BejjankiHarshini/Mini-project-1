# ⚡ QUICK START - COLLEGE MENU & PAYMENT SETUP

## What You're Getting

✅ College menu system (customizable)
✅ Payment method tracking (default: Cash on Delivery)
✅ Token number generation (auto on order submit)
✅ Enhanced student dashboard
✅ 4 comprehensive guides

---

## 3-MINUTE SETUP

### 1. Open Menu File
```
File: c:\Users\bejja\Mini project 1\QR_Smart_Ordering\config\menu_config.py
```

### 2. Edit Your Menu
Find `COLLEGE_MENU` and replace sample items with yours:

```python
"SNACKS": [
    {"id": "SNK001", "name": "Your Item", "description": "Description", "price": 25, "available": True},
    {"id": "SNK002", "name": "Your Item 2", "description": "Description", "price": 30, "available": True}
]
```

### 3. Save File
Press `Ctrl + S`

### 4. Run Application
```bash
python main.py
```

### 5. Test
- Student orders
- Check token appears
- Verify payment method shows

**Done! 🎉**

---

## WHERE EVERYTHING IS

| What | Where | Edit? |
|------|-------|-------|
| Menu items | `config/menu_config.py` | ✅ YES |
| Payment methods | `config/menu_config.py` | ✅ YES (optional) |
| Token settings | `config/menu_config.py` | ✅ YES (optional) |
| College info | `config/menu_config.py` | ✅ YES |
| Student UI | `src/ui/student_dashboard_enhanced.py` | ❌ No |
| Token generator | `src/order_system/token_generator.py` | ❌ No |
| Database | `data/ordering_system.db` | ❌ No |

---

## MENU FILE STRUCTURE

Open `config/menu_config.py` and you'll see:

```python
COLLEGE_MENU = {
    "CATEGORY": [
        {
            "id": "UNIQUE_ID",
            "name": "Item Name",
            "description": "Item details",
            "price": 25,
            "available": True
        }
    ]
}
```

### Replace with Your Items

**Category Names:**
- SNACKS, BREAKFAST, LUNCH, DINNER, BEVERAGES, DESSERTS, SPECIAL

**IDs (must be unique):**
- SNK001, MEAL001, BEV001, etc.

**Price:** Just a number (₹)

**Available:** True (show) or False (hide)

---

## TOKEN NUMBERS

Automatically generated when order submitted:

```
Format: TOK-DDMMYY-XXXX
Example: TOK-070226-0001
```

Student sees after order submitted! ✅

Change prefix in `config/menu_config.py`:
```python
TOKEN_NUMBER_PREFIX = "TOK"     # or "CANTEEN", "T", etc.
```

---

## PAYMENT METHOD

**Default:** Cash on Delivery ✅ (Already set!)

Student sees payment options:
- 💰 Cash on Delivery (Default)
- 💳 Online Prepaid

To add more, edit `PAYMENT_METHODS` in `config/menu_config.py`

---

## QUICK REFERENCE

### Add Menu Item
```python
{
    "id": "SNK001",
    "name": "Samosa",
    "description": "Crispy potato samosa",
    "price": 20,
    "available": True
}
```

### Hide Item Temporarily
Change: `"available": False`

### Change Price
Just change: `"price": 25`

### Add Category
```python
"YOUR_CATEGORY": [
    # Add items here
]
```

---

## DOCUMENTS TO READ

1. **START HERE:** `IMPLEMENTATION_GUIDE.md` (Step-by-step)
2. **Menu Help:** `MENU_CUSTOMIZATION_GUIDE.md` (Detailed menu guide)
3. **Features:** `PAYMENT_TOKEN_GUIDE.md` (Payment/token info)
4. **Overview:** `PAYMENT_TOKEN_FEATURES_SUMMARY.md` (Quick overview)
5. **Changes:** `CHANGES_SUMMARY.md` (What was added)

---

## TESTING CHECKLIST

- [ ] Edit menu in `config/menu_config.py`
- [ ] Save file
- [ ] Run `python main.py`
- [ ] Place test order
- [ ] See token number ✅
- [ ] Verify payment method ✅
- [ ] Scan QR code (optional) ✅

---

## COMMON ISSUES

| Problem | Solution |
|---------|----------|
| Menu not showing | Save file, restart app, check syntax |
| Old menu still showing | Delete `data/ordering_system.db` and restart |
| Token not appearing | Verify order submitted successfully |
| Wrong prices | Check menu_config.py prices |

---

## FILE LOCATIONS

```
Project Root:
├── config/
│   └── menu_config.py           ← EDIT HERE!
├── src/
│   ├── order_system/
│   │   ├── token_generator.py
│   │   ├── menu_loader.py
│   │   └── order_manager.py
│   └── ui/
│       └── student_dashboard_enhanced.py
├── data/
│   ├── ordering_system.db       (Auto-created)
│   └── qr_codes/                (Auto-created)
└── main.py                       ← RUN THIS!
```

---

## FULL WORKFLOW

```
1. Edit config/menu_config.py
   ↓
2. Save file
   ↓
3. Run: python main.py
   ↓
4. Menu loads from config
   ↓
5. Student selects category
   ↓
6. Student picks items
   ↓
7. Student submits order
   ↓
8. TOKEN GENERATED! ✅
   ↓
9. Payment method saved ✅
   ↓
10. Order in database with token ✅
```

---

## SAMPLE MENU

Already in system - just customize:

```python
COLLEGE_MENU = {
    "SNACKS": [
        {"id": "SNK001", "name": "Samosa", ...},
        {"id": "SNK002", "name": "Pakora", ...}
    ],
    "MEALS": [
        {"id": "MEAL001", "name": "Biryani", ...}
    ],
    "BEVERAGES": [
        {"id": "BEV001", "name": "Chai", ...}
    ]
}
```

---

## KEY IMPROVEMENTS

✨ **What's Different:**

| Feature | Before | After |
|---------|--------|-------|
| Menu | Sample only | Your college menu |
| Payment | Not tracked | Saved in DB |
| Token | None | Auto-generated |
| UI | Basic | Enhanced |
| Customization | Code changes | Config file only |

---

## NEXT STEP

→ **Open `IMPLEMENTATION_GUIDE.md` for detailed setup**

---

## SUPPORT

Quick answers:
- **How to add menu?** → `MENU_CUSTOMIZATION_GUIDE.md` (Section: "Adding Your Items")
- **Payment options?** → `PAYMENT_TOKEN_GUIDE.md` (Section: "5. USING QR CODES")
- **Token format?** → `PAYMENT_TOKEN_GUIDE.md` (Section: "2. TOKEN NUMBER SYSTEM")
- **Setup guide?** → `IMPLEMENTATION_GUIDE.md`

---

**Ready? Start with `IMPLEMENTATION_GUIDE.md`! 🚀**
