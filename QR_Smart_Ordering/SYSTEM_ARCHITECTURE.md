# 🏗️ System Architecture - How Everything Works Together

## 🎬 Complete Data Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     QR CODE GENERATION                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  QRCodeGenerator                                            │
│  └─> Generate QR for each menu item                         │
│      └─> Store in: data/qr_codes/                           │
│          (QR_None_Pizza.png, QR_None_Chai.png, etc.)        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              STUDENT DASHBOARD - TAB 1                      │
│                   (Scan QR Code)                            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Student enters: Student ID                                 │
│       ↓                                                      │
│  Option A: QRCodeScanner                                    │
│    └─> Opens webcam                                         │
│        └─> Detects QR code                                  │
│            └─> Calls callback                               │
│                └─> Auto-switch to Tab 2                     │
│       ↓                                                      │
│  Option B: Skip & Browse Menu                               │
│    └─> Go directly to Tab 2                                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│           STUDENT DASHBOARD - TAB 2                         │
│              (Menu & Cart)                                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  MenuManager                                                │
│  └─> Load menu items from database                          │
│      └─> Display in categories:                             │
│          • Beverages (Chai, Coffee, Juice)                  │
│          • Main (Dosa, Idli, Pizza)                         │
│          • Snacks (Samosa, Sandwich)                        │
│                                                              │
│  Student Actions:                                           │
│  ├─> Select Item → Click "Add to Cart"                     │
│  │   └─> Add to cart_items dictionary                       │
│  │       └─> Update cart display                            │
│  │                                                           │
│  ├─> View Cart:                                             │
│  │   └─> Display with Qty, Price, Total                     │
│  │       └─> Auto-calculate total                           │
│  │                                                           │
│  └─> Options:                                               │
│      ├─ Remove Item                                         │
│      ├─ Clear Cart                                          │
│      └─ Checkout                                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                PAYMENT SELECTION DIALOG                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Student selects payment method:                            │
│  ├─ 💵 Cash on Delivery (Default)  ⭐                        │
│  ├─ 💳 Card Payment                                         │
│  ├─ 🏦 Bank Transfer                                        │
│  └─ 📱 UPI                                                  │
│                                                              │
│  Click: "✅ Confirm Payment"                                │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              ORDER CREATION & PROCESSING                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  OrderManager.create_order(student_id)                      │
│  └─> Creates new Order object                              │
│      └─> Generates unique order_id                          │
│                                                              │
│  Add items to order:                                        │
│  ├─> For each item in cart:                                │
│  │   └─> order.add_item(item_id, name, price, qty)         │
│  │       └─> Calculate total_price                          │
│  │                                                           │
│  └─> Set payment method:                                    │
│      └─> order.payment_method = selected_method             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│            🎟️ TOKEN NUMBER GENERATION                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TokenGenerator.get_next_token()                            │
│  ├─> Get today's date                                       │
│  ├─> Check if new day (reset counter if yes)                │
│  ├─> Increment daily counter                                │
│  └─> Format: TOK-DDMMYY-XXXX                                │
│      Example: TOK-070226-0001                               │
│              ├─ TOK = Prefix                                │
│              ├─ 070226 = Date (07 Feb 2026)                 │
│              └─ 0001 = Daily counter                        │
│                                                              │
│  Assign to order:                                           │
│  └─> order.token_number = token                             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│         DATABASE SAVE (with all information)                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Database (SQLite): data/ordering_system.db                 │
│                                                              │
│  Save to 'orders' table:                                    │
│  ├─ order_id        → ORD-20260207-00001                   │
│  ├─ student_id      → STU001                                │
│  ├─ total_price     → 85.00                                 │
│  ├─ status          → pending                               │
│  ├─ token_number    → TOK-070226-0001 ⭐                    │
│  ├─ payment_method  → Cash on Delivery ⭐                   │
│  ├─ payment_status  → Pending ⭐                            │
│  └─ timestamps      → created_at, updated_at                │
│                                                              │
│  Save to 'order_items' table:                               │
│  ├─ (order_id, item_id, name, price, qty)                  │
│  ├─ (ORD-..., FOOD001, Samosa, 20, 1)                       │
│  ├─ (ORD-..., FOOD004, Chai, 15, 1)                         │
│  └─ (ORD-..., FOOD008, Pizza, 50, 1)                        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│           STUDENT DASHBOARD - TAB 3                         │
│         (Order Summary & Receipt)                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ╔═══════════════════════════════════════════════╗          │
│  ║     SMART ORDERING SYSTEM - RECEIPT          ║          │
│  ╚═══════════════════════════════════════════════╝          │
│                                                              │
│  Order ID:           ORD-20260207-00001                     │
│  Student ID:         STU001                                 │
│  Date & Time:        2026-02-07 14:35:22                   │
│                                                              │
│  ───────────────────────────────────────────────           │
│  Items Ordered:                                             │
│  ───────────────────────────────────────────────           │
│  Samosa                         x1  ₹20.00                  │
│  Chai                           x1  ₹15.00                  │
│  Pizza                          x1  ₹50.00                  │
│                                                              │
│  ───────────────────────────────────────────────           │
│  TOTAL AMOUNT:                   ₹85.00                     │
│                                                              │
│  ───────────────────────────────────────────────           │
│  🎟️  TOKEN NUMBER: TOK-070226-0001 ⭐⭐⭐                     │
│  ───────────────────────────────────────────────           │
│                                                              │
│  Payment Method:     Cash on Delivery                       │
│  Status:             Pending                                │
│                                                              │
│  ───────────────────────────────────────────────           │
│  Thank you for your order!                                  │
│  ═══════════════════════════════════════════════           │
│                                                              │
│  Actions:                                                   │
│  ├─ 🖨️ Print Receipt                                       │
│  ├─ 📋 Copy to Clipboard                                   │
│  └─ 🔄 New Order                                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│            ADMIN DASHBOARD (View Results)                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Admin views all orders:                                    │
│  ├─ Order ID      │ Student │ Status │ Total │ Token        │
│  ├─ ORD-26-00001  │ STU001  │ Pending│ ₹85   │ TOK-070226-0001 │
│  ├─ ORD-26-00002  │ STU002  │ Pending│ ₹125  │ TOK-070226-0002 │
│  └─ ...more...    │         │        │       │                 │
│                                                              │
│  Statistics:                                                │
│  ├─ Total Menu Items: 8                                     │
│  ├─ Total Orders: 2                                         │
│  ├─ Total Revenue: ₹210                                     │
│  └─ Total Students: 5                                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Component Interactions

```
┌─────────────────────────────────────────────────────────────┐
│                      MAIN.PY                                │
│         (Application Entry Point)                          │
├─────────────────────────────────────────────────────────────┤
│                         ↓                                    │
│     Database (db_manager.py)                               │
│     └─> Initialize SQLite database                         │
│         └─> Create tables (orders, order_items, etc.)      │
│             └─> Load sample data                           │
│                                                             │
│     MenuManager (menu_manager.py)                          │
│     └─> Load menu from database                            │
│         └─> Provide menu items to UI                       │
│                                                             │
│     OrderManager (order_manager.py)                        │
│     └─> Create Order objects                               │
│         └─> Manage order lifecycle                         │
│             └─> Submit orders to database                  │
│                                                             │
│     QRCodeGenerator (qr_generator.py)                      │
│     └─> Generate QR codes for items                        │
│         └─> Save to data/qr_codes/                         │
│                                                             │
│     StudentDashboardComplete (UI)                          │
│     ├─> Display menu                                       │
│     ├─> Manage cart                                        │
│     ├─> Handle checkout                                    │
│     └─> Integrate TokenGenerator                           │
│                                                             │
│     TokenGenerator (token_generator.py)                    │
│     └─> Generate unique tokens                             │
│         └─> Format: TOK-DDMMYY-XXXX                        │
│             └─> Daily counter reset                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Order Processing Loop

```
START
  │
  ├─→ Student enters ID
  │
  ├─→ [QR Scanner OR Skip & Browse]
  │
  ├─→ MenuManager displays menu
  │
  ├─→ Student adds items to cart
  │   ├─ Item 1: Pizza (₹50)
  │   ├─ Item 2: Chai (₹15)
  │   └─ Item 3: Samosa (₹20)
  │       Total: ₹85
  │
  ├─→ Student clicks "Checkout"
  │
  ├─→ Payment dialog shows
  │
  ├─→ Student selects "Cash on Delivery"
  │
  ├─→ OrderManager.create_order()
  │   └─ Creates Order object
  │       └─ Generates order_id: ORD-20260207-00001
  │
  ├─→ Add items to order
  │   └─ order.add_item() × 3
  │
  ├─→ TokenGenerator.get_next_token()
  │   └─ Returns: TOK-070226-0001
  │
  ├─→ Set order details
  │   ├─ order.token_number = TOK-070226-0001
  │   ├─ order.payment_method = Cash on Delivery
  │   └─ order.payment_status = Pending
  │
  ├─→ Database.update_order_payment()
  │   └─ Save to orders table with ALL details
  │
  ├─→ Display receipt with token
  │   ├─ Order ID
  │   ├─ Items
  │   ├─ Total
  │   └─ 🎟️ TOKEN: TOK-070226-0001 ⭐
  │
  ├─→ Admin can view order
  │   └─ See token in dashboard
  │
  └─→ END

NEXT ORDER:
  │
  ├─→ New student (STU002)
  │
  ├─→ Same process repeats...
  │
  └─→ Token auto-increments: TOK-070226-0002
```

---

## 💾 Database Schema

```
DATABASE: data/ordering_system.db (SQLite)

┌──────────────────────────────────┐
│      ORDERS TABLE                │
├──────────────────────────────────┤
│ order_id (PK)                    │
│ student_id (FK)                  │
│ total_price                      │
│ status                           │
│ token_number ⭐ NEW              │
│ payment_method ⭐ NEW            │
│ payment_status ⭐ NEW            │
│ created_at                       │
│ updated_at                       │
└──────────────────────────────────┘
        ↓ one-to-many
┌──────────────────────────────────┐
│    ORDER_ITEMS TABLE             │
├──────────────────────────────────┤
│ order_id (FK, PK)                │
│ item_id (FK, PK)                 │
│ name                             │
│ price                            │
│ quantity                         │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│    MENU_ITEMS TABLE              │
├──────────────────────────────────┤
│ item_id (PK)                     │
│ name                             │
│ price                            │
│ category                         │
│ available                        │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│    STUDENTS TABLE                │
├──────────────────────────────────┤
│ student_id (PK)                  │
│ name                             │
│ email                            │
│ class                            │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│    ADMINS TABLE                  │
├──────────────────────────────────┤
│ admin_id (PK)                    │
│ username                         │
│ password_hash                    │
│ email                            │
└──────────────────────────────────┘
```

---

## 📦 Module Dependencies

```
main.py
├── database/db_manager.py
│   └── sqlite3
├── order_system/order_manager.py
│   ├── datetime
│   └── json
├── order_system/menu_manager.py
├── order_system/token_generator.py
│   └── datetime
├── qr_module/qr_generator.py
│   ├── qrcode
│   └── PIL (Pillow)
├── qr_module/qr_scanner.py
│   ├── cv2 (OpenCV)
│   ├── pyzbar
│   └── threading
└── ui/student_dashboard_complete.py
    ├── tkinter
    ├── threading
    └── datetime
```

---

## ✨ Key Data Flow

```
User Action → UI Event → Component Call → Database Update → Display Result

Example: Add Pizza to Cart
──────────────────────────
User clicks "Add to Cart"
    ↓
StudentDashboardComplete.add_to_cart()
    ↓
MenuManager.get_menu_item(name)
    ↓
Database.get_menu_item(name) → Returns item object
    ↓
cart_items[item_id] = {name, price, qty}
    ↓
StudentDashboardComplete.update_cart_display()
    ↓
Cart tree updated: "Pizza | Qty: 1 | ₹50.00"
    ↓
Total recalculated: ₹50.00 displayed

Example: Checkout & Generate Token
────────────────────────────────────
User clicks "Checkout"
    ↓
StudentDashboardComplete.show_payment_dialog()
    ↓
User selects "Cash on Delivery"
    ↓
StudentDashboardComplete.submit_order()
    ↓
OrderManager.create_order(student_id)
    ↓
Order object created with items added
    ↓
TokenGenerator.get_next_token()
    ↓
Token generated: "TOK-070226-0001"
    ↓
Database.update_order_payment(order_id, payment_method, token, status)
    ↓
Order saved with token
    ↓
StudentDashboardComplete.display_order_summary()
    ↓
Receipt displayed with TOKEN ⭐
```

---

## 🎯 System Architecture Summary

Your system has **7 main layers:**

1. **UI Layer** (StudentDashboardComplete, AdminUI)
   - Tkinter-based GUI with tabs
   - Handles user interaction

2. **Order Processing Layer** (OrderManager)
   - Creates orders
   - Manages order lifecycle

3. **Token Generation Layer** (TokenGenerator)
   - Generates unique tokens
   - TOK-DDMMYY-XXXX format
   - Daily reset logic

4. **Menu Management Layer** (MenuManager)
   - Loads menu from database
   - Provides menu data to UI

5. **QR Code Layer** (QRCodeGenerator, QRCodeScanner)
   - Generates QR codes
   - Scans with webcam

6. **Database Layer** (Database/db_manager.py)
   - SQLite operations
   - Stores all data

7. **Configuration Layer** (config/menu_config.py)
   - Menu customization
   - Settings management

All layers work together to create a **complete Smart Ordering System**! 🎉
