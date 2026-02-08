"""
Output Examples and Expected Results
"""

# ============================================================
# APPLICATION STARTUP OUTPUT
# ============================================================

STARTUP_OUTPUT = """
🚀 Initializing Smart Ordering System...
✓ Database already initialized

📋 AVAILABLE MENU ITEMS:
------------------------------------------------------------

Snacks:
   • Samosa - ₹20 (FOOD001)
   • Sandwich - ₹35 (FOOD007)

Main:
   • Idli - ₹30 (FOOD002)
   • Dosa - ₹40 (FOOD003)
   • Pizza - ₹50 (FOOD008)

Beverages:
   • Chai - ₹15 (FOOD004)
   • Coffee - ₹20 (FOOD005)
   • Juice - ₹25 (FOOD006)

------------------------------------------------------------

🎯 Launching GUI Application...
"""

# ============================================================
# DATABASE INITIALIZATION OUTPUT
# ============================================================

DB_INIT_OUTPUT = """
============================================================
🎓 CLASSROOM SMART ORDERING SYSTEM - INITIALIZATION
============================================================

[1/5] Initializing database...
   ✓ Database initialized successfully

[2/5] Adding sample students...
   ✓ Added 5 students
   Students: STU001, STU002, STU003, STU004, STU005

[3/5] Adding menu items...
   ✓ QR Code generated: data/qr_codes/QR_FOOD001_Samosa.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD002_Idli.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD003_Dosa.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD004_Chai.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD005_Coffee.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD006_Juice.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD007_Sandwich.png
   ✓ QR Code generated: data/qr_codes/QR_FOOD008_Pizza.png
   ✓ Added 8 menu items

[4/5] Adding admin user...
   ✓ Admin user added (Username: admin, Password: admin123)

[5/5] Generating QR codes...
   ✓ Generated 8 QR codes

============================================================
✅ INITIALIZATION COMPLETE!
============================================================

📊 SYSTEM STATISTICS:
------------------------------------------------------------
   • Menu Items: 8
   • Students: 5
   • Total Orders: 0
   • Total Revenue: ₹0
------------------------------------------------------------
"""

# ============================================================
# QR CODE GENERATION OUTPUT
# ============================================================

QR_GENERATION_OUTPUT = """
Generating QR Codes...

✓ QR Code generated: data/qr_codes/QR_FOOD001_Samosa.png
✓ QR Code generated: data/qr_codes/QR_FOOD002_Idli.png
✓ QR Code generated: data/qr_codes/QR_FOOD003_Dosa.png
✓ QR Code generated: data/qr_codes/QR_FOOD004_Chai.png
✓ QR Code generated: data/qr_codes/QR_FOOD005_Coffee.png
✓ QR Code generated: data/qr_codes/QR_FOOD006_Juice.png
✓ QR Code generated: data/qr_codes/QR_FOOD007_Sandwich.png
✓ QR Code generated: data/qr_codes/QR_FOOD008_Pizza.png

✅ Successfully generated 8 QR codes!

QR Code Data Format:
ITEM_ID:FOOD001|NAME:Samosa|PRICE:20
"""

# ============================================================
# QR CODE SCANNING OUTPUT
# ============================================================

QR_SCANNING_OUTPUT = """
📷 QR Code Scanner Started. Press 'q' to quit

[Scanner window opens with webcam feed]

✓ QR Code Detected: ITEM_ID:FOOD001|NAME:Samosa|PRICE:20

Parsed QR Data:
  ITEM_ID: FOOD001
  NAME: Samosa
  PRICE: 20

✓ Item successfully added to cart!
"""

# ============================================================
# ORDER CREATION OUTPUT
# ============================================================

ORDER_CREATION_OUTPUT = """
Student Places Order:

1. Student ID: STU001 starts new order
   ✓ Order created: ORD_20260207143025_4567

2. Student scans/selects items:
   ✓ Item added to order: Samosa - ₹20 (qty: 1)
   ✓ Item added to order: Chai - ₹15 (qty: 1)
   ✓ Item added to order: Sandwich - ₹35 (qty: 2)

3. Order Summary:
   Order ID: ORD_20260207143025_4567
   Student: STU001 (Raj Kumar)
   
   Items:
   - Samosa (₹20) x 1 = ₹20
   - Chai (₹15) x 1 = ₹15
   - Sandwich (₹35) x 2 = ₹70
   
   Total: ₹105
   Status: Pending

4. Student submits order
   ✓ Order ORD_20260207143025_4567 submitted successfully
"""

# ============================================================
# ORDER TRACKING OUTPUT
# ============================================================

ORDER_TRACKING_OUTPUT = """
Admin Dashboard - Order Tracking:

All Orders:
┌─────────────────────┬────────┬──────────┬──────────┐
│ Order ID            │ Student│ Status   │ Total (₹)│
├─────────────────────┼────────┼──────────┼──────────┤
│ ORD_20260207143025  │ STU001 │ Pending  │ 105      │
│ ORD_20260207143456  │ STU002 │ Confirmed│ 85       │
│ ORD_20260207143789  │ STU003 │ Preparing│ 120      │
│ ORD_20260207144012  │ STU004 │ Ready    │ 90       │
│ ORD_20260207144345  │ STU005 │ Delivered│ 110      │
└─────────────────────┴────────┴──────────┴──────────┘

Status Transitions:
Pending → Confirmed → Preparing → Ready → Delivered

Admin can update order status and mark as delivered
"""

# ============================================================
# SYSTEM STATISTICS OUTPUT
# ============================================================

STATISTICS_OUTPUT = """
📊 SYSTEM STATISTICS:
============================================================

Dashboard Overview:
┌──────────────────────────────────────────────────────┐
│  Total Menu Items: 8                                 │
│  Total Students: 5                                   │
│  Total Orders: 25                                    │
│  Total Revenue: ₹2,840                               │
└──────────────────────────────────────────────────────┘

Menu Items by Category:
  Snacks: 2 items
  Main: 3 items
  Beverages: 3 items

Orders by Status:
  Pending: 3 orders
  Confirmed: 5 orders
  Preparing: 4 orders
  Ready: 8 orders
  Delivered: 5 orders

Top Selling Items:
  1. Chai - 18 orders - ₹270
  2. Samosa - 15 orders - ₹300
  3. Sandwich - 12 orders - ₹420
  4. Dosa - 10 orders - ₹400
  5. Pizza - 8 orders - ₹400
"""

# ============================================================
# DATABASE QUERY EXAMPLES
# ============================================================

DATABASE_EXAMPLES = """
Database Operations Examples:

1. Get Menu Items:
   >>> menu_items = db.get_all_menu_items()
   >>> for item in menu_items:
   ...     print(f"{item['name']} - ₹{item['price']}")
   Samosa - ₹20
   Idli - ₹30
   Dosa - ₹40
   ...

2. Create Order:
   >>> order = order_manager.create_order('STU001')
   >>> order_manager.add_item_to_order(order.order_id, 'FOOD001', 'Samosa', 20, 1)
   ✓ Item added to order ORD_20260207143025_4567
   >>> order_manager.submit_order(order.order_id)
   ✓ Order ORD_20260207143025_4567 submitted successfully

3. Get Student Orders:
   >>> orders = db.get_student_orders('STU001')
   >>> for order in orders:
   ...     print(f"Order {order['order_id']}: {order['status']} - ₹{order['total_price']}")
   Order ORD_20260207143025: Pending - ₹105

4. Update Order Status:
   >>> db.update_order_status('ORD_20260207143025', 'confirmed')
   ✓ Order status updated to confirmed
"""

# ============================================================
# API ENDPOINTS OUTPUT
# ============================================================

API_ENDPOINTS_OUTPUT = """
REST API Endpoints:

1. Get All Menu Items:
   GET /api/menu
   Response: [
     {"item_id": "FOOD001", "name": "Samosa", "price": 20, "available": true},
     {"item_id": "FOOD002", "name": "Idli", "price": 30, "available": true},
     ...
   ]

2. Place Order:
   POST /api/orders
   Request: {
     "student_id": "STU001",
     "items": [
       {"item_id": "FOOD001", "quantity": 1},
       {"item_id": "FOOD004", "quantity": 1}
     ]
   }
   Response: {"order_id": "ORD_20260207143025", "status": "confirmed", "total": 35}

3. Get Order Status:
   GET /api/orders/status/ORD_20260207143025
   Response: {"status": "preparing", "estimated_time": "10 mins"}

4. Get Student Orders:
   GET /api/orders/STU001
   Response: [
     {"order_id": "ORD_20260207143025", "status": "ready", "total": 105},
     {"order_id": "ORD_20260207144056", "status": "delivered", "total": 85}
   ]
"""

if __name__ == "__main__":
    print("QR Code-Driven Smart Ordering Framework")
    print("Sample Output Examples\n")
    print(STARTUP_OUTPUT)
