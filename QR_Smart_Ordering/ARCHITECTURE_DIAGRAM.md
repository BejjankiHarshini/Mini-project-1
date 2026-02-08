# 📊 SYSTEM ARCHITECTURE - COLLEGE MENU & PAYMENT FLOW

## End-to-End Order Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     STUDENT ORDERING FLOW                        │
└─────────────────────────────────────────────────────────────────┘

STEP 1: Student Opens App
   ↓
   python main.py
   ↓
   ┌─────────────────────────────┐
   │ Login Screen                │
   │ [👤 Student Dashboard]      │
   │ [⚙️  Admin Dashboard]       │
   │ [🔲 Generate QR Codes]      │
   │ [❌ Exit]                   │
   └─────────────────────────────┘

STEP 2: Student Selects Student Dashboard
   ↓
   ┌─────────────────────────────────────────────────────────────┐
   │           STUDENT DASHBOARD (Enhanced)                      │
   ├──────────────────────────┬──────────────────────────────────┤
   │                          │                                  │
   │  SELECT CATEGORY         │  PAYMENT SELECTION              │
   │  ┌──────────────────┐    │  ┌────────────────────────────┐ │
   │  │ ▼ SNACKS        │    │  │ ○ Cash on Delivery         │ │
   │  │                  │    │  │   (Default)                │ │
   │  │ MENU ITEMS:      │    │  │                            │ │
   │  │ ┌─────────────┐  │    │  │ ○ Online Prepaid          │ │
   │  │ │ Samosa ₹20 │  │    │  │                            │ │
   │  │ └─────────────┘  │    │  └────────────────────────────┘ │
   │  │ ┌─────────────┐  │    │                                  │
   │  │ │ Pakora ₹30 │  │    │  CART ITEMS:                    │
   │  │ └─────────────┘  │    │  • Samosa x2 = ₹40           │ │
   │  │ ┌─────────────┐  │    │  • Chai x1 = ₹15             │ │
   │  │ │ Chai ₹15   │  │    │                                  │
   │  │ └─────────────┘  │    │  Total: ₹55                     │
   │  │                  │    │                                  │
   │  │ [➕ Add to Cart]  │    │  [✅ SUBMIT ORDER]              │
   │  └──────────────────┘    │                                  │
   │                          └──────────────────────────────────┘
   └──────────────────────────┴──────────────────────────────────┘

STEP 3: Add Items & Select Payment
   ↓
   Items added to cart
   Payment method selected (default: Cash on Delivery)

STEP 4: Submit Order
   ↓
   System processes:
   ┌─────────────────────────────────────────┐
   │ 1. Generate Token Number                │
   │    TOK-070226-0001                      │
   │                                         │
   │ 2. Set Payment Method                   │
   │    "Cash on Delivery"                   │
   │                                         │
   │ 3. Calculate Total                      │
   │    ₹55.00                               │
   │                                         │
   │ 4. Save to Database                     │
   │    ✓ Order saved                        │
   │    ✓ Token saved                        │
   │    ✓ Payment method saved               │
   │                                         │
   │ 5. Display Success Screen               │
   └─────────────────────────────────────────┘

STEP 5: Success Screen
   ↓
   ┌─────────────────────────────────┐
   │  ✅ ORDER SUBMITTED!            │
   │                                 │
   │  Order ID: ORD_XXXXX            │
   │  🎟️ TOKEN: TOK-070226-0001      │
   │                                 │
   │  Payment: Cash on Delivery      │
   │  Total: ₹55.00                  │
   │                                 │
   │  Items:                         │
   │  • Samosa x2 = ₹40             │
   │  • Chai x1 = ₹15               │
   │                                 │
   │  ⏳ Status: PENDING             │
   │  ⏱️ Wait for token to be called!│
   └─────────────────────────────────┘

STEP 6: Student Uses Token
   ↓
   Student shows token when order is ready:
   "🎟️ TOK-070226-0001"
   ↓
   Staff gives order to student
```

---

## Data Flow Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                    CONFIGURATION LAYER                           │
└──────────────────────────────────────────────────────────────────┘
                              ↓
                   config/menu_config.py
                              ↓
        ┌─────────────────────┬─────────────────────┐
        │                     │                     │
    COLLEGE_MENU      PAYMENT_METHODS      TOKEN_SETTINGS
        │                     │                     │
    [Items & Prices]  [Cash/Prepaid]     [Prefix/Daily]
        │                     │                     │
        └─────────────────────┴─────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │   Menu Loader (On App Startup)         │
        │   Load config → SQLite Database        │
        └─────────────────────────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │     DATABASE LAYER                      │
        │  (data/ordering_system.db)             │
        └─────────────────────────────────────────┘
                              ↓
    ┌─────────────────────────────────────────────────────┐
    │          BUSINESS LOGIC LAYER                       │
    ├─────────────────┬──────────────┬──────────────────┤
    │                 │              │                  │
    │  Order Manager  │ Menu Manager │ Token Generator  │
    │  - Create Order │ - Get Items  │ - Generate Token │
    │  - Add Items    │ - Filter Cat │ - Format Token   │
    │  - Submit Order │ - Check Avail│ - Daily Counter  │
    │  - Calculate    │              │                  │
    └─────────────────┴──────────────┴──────────────────┘
                              ↓
    ┌─────────────────────────────────────────────────────┐
    │           PRESENTATION LAYER (UI)                  │
    ├─────────────────┬──────────────┬──────────────────┤
    │                 │              │                  │
    │  Student UI     │   Admin UI   │  Enhanced UI     │
    │  - Categories   │  - Orders    │  - Payment opts  │
    │  - Menu Items   │  - Statistics│  - Token display │
    │  - Cart         │  - Manage    │  - Better layout │
    └─────────────────┴──────────────┴──────────────────┘
```

---

## Database Schema (Orders Table)

```
┌─────────────────────────────────────────────────────────────┐
│                    ORDERS TABLE                             │
├─────────────────────┬──────────┬────────────────────────────┤
│ Field               │ Type     │ Notes                      │
├─────────────────────┼──────────┼────────────────────────────┤
│ order_id (PK)       │ TEXT     │ Unique order identifier    │
│ student_id (FK)     │ TEXT     │ Link to student           │
│ token_number (NEW)  │ TEXT     │ e.g., "TOK-070226-0001"  │
│ status              │ TEXT     │ pending/ready/delivered    │
│ total_price         │ REAL     │ Order amount              │
│ payment_method (NEW)│ TEXT     │ "Cash on Delivery"        │
│ payment_status (NEW)│ TEXT     │ pending/completed/failed   │
│ created_at          │ TIMESTAMP│ Order creation time       │
│ updated_at          │ TIMESTAMP│ Last update time          │
└─────────────────────┴──────────┴────────────────────────────┘

  ↓ Linked to:

┌─────────────────────────────────────────────────────────────┐
│              ORDER_ITEMS TABLE                              │
├─────────────────┬──────────┬──────────────────────────────┤
│ order_id (FK)   │ item_id  │ Item ordered               │
│ item_name       │ price    │ Price when ordered         │
│ quantity        │ Total    │ Quantity x Price           │
└─────────────────┴──────────┴──────────────────────────────┘

  ↓ Linked to:

┌─────────────────────────────────────────────────────────────┐
│              MENU_ITEMS TABLE                               │
├─────────────────┬──────────┬──────────────────────────────┤
│ item_id (PK)    │ name     │ Item name                  │
│ description     │ price    │ Item price                 │
│ category        │ available│ Show/hide item             │
└─────────────────┴──────────┴──────────────────────────────┘
```

---

## Component Interaction

```
┌─────────────────────────────────────────────────────────────┐
│ STUDENT PLACES ORDER                                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ StudentDashboardEnhanced (UI)         │
        │ - Shows menu from MenuManager        │
        │ - Shows payment options              │
        │ - On submit: calls OrderManager      │
        └───────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ OrderManager.create_order()           │
        │ - Creates Order object                │
        │ - Adds items to order                 │
        │ - Sets payment method                │
        └───────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ TokenGenerator.get_next_token()       │
        │ - Generates: TOK-070226-0001          │
        │ - Sets counter + 1                   │
        │ - Assigns to order                   │
        └───────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ OrderManager.submit_order()           │
        │ - Calls Database.save_order()        │
        │ - Saves with token & payment info    │
        │ - Returns success                    │
        └───────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ Order Saved to Database               │
        │ With:                                 │
        │  • Token number                       │
        │  • Payment method                     │
        │  • All order details                  │
        └───────────────────────────────────────┘
                              ↓
        ┌───────────────────────────────────────┐
        │ Success Screen Shows:                 │
        │ 🎟️ TOKEN: TOK-070226-0001            │
        │ 💳 PAYMENT: Cash on Delivery         │
        │ 💰 TOTAL: ₹55                        │
        └───────────────────────────────────────┘
```

---

## File Organization

```
QR_Smart_Ordering/
│
├── 📋 config/
│   ├── menu_config.py              ← EDIT HERE FOR MENU!
│   └── __init__.py
│
├── 📦 src/
│   ├── order_system/
│   │   ├── order_manager.py        ← Order creation/management
│   │   ├── menu_manager.py         ← Menu management
│   │   ├── token_generator.py      ← NEW! Token generation
│   │   ├── menu_loader.py          ← NEW! Load config→DB
│   │   └── __init__.py
│   │
│   ├── database/
│   │   ├── db_manager.py           ← Modified for token/payment
│   │   ├── db_init.py
│   │   └── __init__.py
│   │
│   ├── ui/
│   │   ├── dashboard.py
│   │   ├── student_dashboard_enhanced.py  ← NEW!
│   │   └── __init__.py
│   │
│   ├── qr_module/
│   └── __init__.py
│
├── 📚 data/
│   ├── ordering_system.db          ← Database (auto-created)
│   ├── qr_codes/                   ← QR code images
│   └── backups/
│
├── 📖 GUIDES (Documentation)
│   ├── QUICK_START.md              ← START HERE!
│   ├── IMPLEMENTATION_GUIDE.md      ← Step-by-step
│   ├── MENU_CUSTOMIZATION_GUIDE.md  ← Menu details
│   ├── PAYMENT_TOKEN_GUIDE.md       ← Features
│   ├── PAYMENT_TOKEN_FEATURES_SUMMARY.md
│   └── CHANGES_SUMMARY.md
│
├── main.py                          ← Run this
├── demo.py
├── test_app.py
└── requirements.txt
```

---

## Data Transformation Flow

```
config/menu_config.py
    │
    │ { "SNACKS": [{"id": "SNK001", "name": "Samosa", ...}] }
    │
    ↓
MenuLoader.load_menu_to_database()
    │
    ↓
Insert into menu_items table
    │ item_id    | name    | price | category
    │ SNK001     | Samosa  | 20    | SNACKS
    │
    ↓
StudentDashboardEnhanced displays items
    │
    ↓
Student selects item → OrderManager.add_item_to_order()
    │
    ↓
Order object updated
    │ item: {id: "SNK001", name: "Samosa", price: 20, qty: 2}
    │
    ↓
Student submits order → TokenGenerator generates token
    │
    ↓
Token created: TOK-070226-0001
    │
    ↓
OrderManager.submit_order() → Database.save_order()
    │
    ↓
Orders table updated with:
    │ order_id | student_id | token_number | payment_method | status
    │ ORD_xxx  | STU001     | TOK-070226... | Cash on Delivery | pending
    │
    ↓
Admin views in Dashboard
```

---

## Token Counter Example

```
Day 1: February 7, 2026
─────────────────────────
Order 1: TOK-070226-0001  ← Counter: 1
Order 2: TOK-070226-0002  ← Counter: 2
Order 3: TOK-070226-0003  ← Counter: 3
...
Last:    TOK-070226-0045  ← Counter: 45

Day 2: February 8, 2026 (New Day)
─────────────────────────
Counter Resets!
Order 1: TOK-080226-0001  ← Counter resets to 1
Order 2: TOK-080226-0002  ← Counter: 2
...

Day 3: February 9, 2026
─────────────────────────
Counter Resets Again!
Order 1: TOK-090226-0001  ← Counter resets to 1
```

---

## Summary

**Configuration** → **Database** → **Business Logic** → **UI** → **User**

All connected through:
- `menu_config.py` (Central config)
- Database (SQLite)
- Classes (OrderManager, TokenGenerator, MenuLoader)
- UI (StudentDashboardEnhanced)

**One-time setup:** Edit `menu_config.py`
**Automatic:** Menu loads, tokens generate, payments track!
