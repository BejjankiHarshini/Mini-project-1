# 🍔 Complete Smart Ordering System - Workflow Guide

## ✅ What's Ready to Use

Your QR Smart Ordering System now has the complete end-to-end workflow:

### 1️⃣ **QR Code Display & Scanning**
   - System generates QR codes for menu items
   - Located in: `data/qr_codes/`

### 2️⃣ **Student Dashboard with Multiple Tabs**
   - **Tab 1: Scan QR Code** - Student ID entry and QR scanner
   - **Tab 2: Menu & Cart** - Browse menu, add items to cart
   - **Tab 3: Order Summary** - Receipt with token number

### 3️⃣ **Complete Order Workflow**
   - Enter Student ID
   - Scan QR code (or skip to browse menu)
   - Select food items from menu
   - Add items to cart with quantity
   - View cart total
   - Proceed to checkout
   - Select payment method
   - **🎟️ Token Number Auto-Generated**
   - View receipt with all details

---

## 🚀 How to Use the System

### **Step 1: Start the Application**
```bash
cd "c:\Users\bejja\Mini project 1\QR_Smart_Ordering"
python main.py
```

### **Step 2: Select "Student Dashboard"**
Click the green "👤 Student Dashboard" button

### **Step 3: Enter Student ID**
Enter any student ID (e.g., STU001, STU002, etc.)

### **Step 4: Either:
**Option A: Scan QR Code**
- Click "📷 Start QR Scanner"
- Show a QR code from the `data/qr_codes/` folder
- System will detect and load menu

**Option B: Skip QR and Browse**
- Click "⏭️ Skip & Browse Menu"
- Menu will load directly

### **Step 5: Select and Add Items**
- Browse available menu items
- Click to select an item
- Click "➕ Add to Cart"
- Repeat for more items

### **Step 6: Proceed to Checkout**
- View cart with quantities and totals
- Click "✅ Checkout"

### **Step 7: Select Payment Method**
Choose one of:
- 💵 Cash on Delivery (Default)
- 💳 Card Payment
- 🏦 Bank Transfer
- 📱 UPI

Click "✅ Confirm Payment"

### **Step 8: View Order Receipt**
Receipt automatically displays with:
- ✅ Order ID
- ✅ Student ID
- ✅ **🎟️ TOKEN NUMBER** (Auto-generated)
- ✅ Items ordered with quantities and prices
- ✅ Total amount
- ✅ Payment method
- ✅ Timestamp

---

## 🎟️ Token Number Format

Tokens are generated in format: **TOK-DDMMYY-XXXX**

Example: **TOK-070226-0001**

- `TOK` - Prefix
- `070226` - Date (07 Feb 2026)
- `0001` - Sequential counter

**Auto-Reset Features:**
- Counter resets daily at midnight
- Each new day starts from 0001
- Unique for each order

---

## 📋 Current Database Setup

### Available Menu Items:
```
Beverages:
  • Chai - ₹15
  • Coffee - ₹20
  • Juice - ₹25

Main:
  • Dosa - ₹40
  • Idli - ₹30
  • Pizza - ₹50

Snacks:
  • Samosa - ₹20
  • Sandwich - ₹35
```

### Sample Students (for testing):
- STU001 - Raj Kumar
- STU002 - Priya Singh
- STU003 - Amit Patel
- STU004 - Neha Verma
- STU005 - Vikram sharma

### Admin Access:
- Username: `admin`
- Password: `admin123`

---

## 🎯 Complete Feature List

### ✅ **QR Code Features**
- [x] QR code generation for menu items
- [x] QR code scanner with webcam
- [x] QR detection callback
- [x] Menu auto-loads after scan

### ✅ **Student Dashboard**
- [x] Multiple tabs interface
- [x] Student ID entry
- [x] Menu browsing with categories
- [x] Search/filter functionality
- [x] Add to cart with quantity
- [x] Remove items from cart
- [x] Clear cart option
- [x] Real-time cart total calculation

### ✅ **Payment System**
- [x] Multiple payment methods
- [x] Cash on Delivery default
- [x] Payment selection dialog
- [x] Payment status tracking

### ✅ **Token Generation**
- [x] Auto-token generation on order submit
- [x] TOK-DDMMYY-XXXX format
- [x] Daily counter reset
- [x] Token saved to database

### ✅ **Order Management**
- [x] Order creation
- [x] Item addition with quantities
- [x] Order submission
- [x] Total calculation
- [x] Order status tracking

### ✅ **Receipt System**
- [x] Professional receipt formatting
- [x] Token display on receipt
- [x] Item breakdown
- [x] Total amount
- [x] Payment details
- [x] Timestamp
- [x] Copy to clipboard option
- [x] Print to console option

### ✅ **Database**
- [x] SQLite with updated schema
- [x] `token_number` column
- [x] `payment_method` column
- [x] `payment_status` column
- [x] Order-item relationships
- [x] Student tracking

---

## 🔧 Key Components

### **StudentDashboardComplete** (`src/ui/student_dashboard_complete.py`)
- New enhanced UI with tabs
- Integrated QR scanner
- Cart management
- Payment selection
- Receipt generation

### **TokenGenerator** (`src/order_system/token_generator.py`)
- Generates unique tokens
- Daily counter reset
- TOK-DDMMYY-XXXX format
- Database integration

### **Database Updates** (`src/database/db_manager.py`)
- New `update_order_payment()` method
- Stores token, payment method, payment status
- Full order tracking

### **Order Class** (`src/order_system/order_manager.py`)
- Extended with payment and token support
- Item management
- Total calculation

---

## 📊 Sample Workflow Output

```
🚀 Initializing Smart Ordering System...

============================================================
🎓 CLASSROOM SMART ORDERING SYSTEM - INITIALIZATION
============================================================

[1/5] Initializing database...
✓ Database initialized successfully

[2/5] Adding sample students...
✓ Added 5 students

[3/5] Adding menu items...
✓ Added 8 menu items

[4/5] Adding admin user...
✓ Admin user added

[5/5] Generating QR codes...
✓ Generated 8 QR codes

✅ INITIALIZATION COMPLETE!

📊 SYSTEM STATISTICS:
• Menu Items: 8
• Students: 5
• Total Orders: 0
• Total Revenue: ₹0

📋 AVAILABLE MENU ITEMS:
Beverages, Main, Snacks

🎯 Launching GUI Application...
```

---

## 🧪 Testing Instructions

### **Full Workflow Test:**
1. ✅ Run `python main.py`
2. ✅ Click "Student Dashboard"
3. ✅ Enter Student ID: `STU001`
4. ✅ Click "⏭️ Skip & Browse Menu" (or scan QR)
5. ✅ Add 2-3 items to cart
6. ✅ Click "✅ Checkout"
7. ✅ Select payment method
8. ✅ Verify receipt shows:
   - Order ID
   - Student ID
   - **🎟️ Token Number** (e.g., TOK-070226-0001)
   - Items
   - Total
   - Payment Method
9. ✅ Test "🖨️ Print Receipt" - outputs to console
10. ✅ Test "📋 Copy to Clipboard" - copies receipt
11. ✅ Click "🔄 New Order" to start fresh

### **QR Scanner Test:**
1. Open `data/qr_codes/` folder
2. Select any QR code image
3. Use your phone or QR code decoder to display it
4. Click "📷 Start QR Scanner" in app
5. Show QR code to camera
6. Verify menu auto-loads

### **Admin Test:**
1. Click "⚙️ Admin Dashboard"
2. Username: `admin`
3. Password: `admin123`
4. Verify all orders display with tokens
5. Check statistics show correct totals

---

## 💡 What You Can Do Next

### **Enhancements Available:**
1. **Add Menu Images** 
   - Already ready! See `EXACT_IMAGE_LOCATION.md`
   - Put menu image in: `data/images/menu.png`

2. **Customize Menu**
   - Edit: `config/menu_config.py`
   - Add your college menu items

3. **Display Menu Image in Dashboard**
   - Add to StudentDashboardComplete
   - Show image above menu list

4. **Generate QR for Special Menu**
   - Use your college menu picture
   - Generate QR codes that link to it

5. **Analytics Dashboard**
   - View revenue by category
   - Popular items report
   - Student ordering patterns

---

## 🐛 Troubleshooting

### **QR Scanner Not Working:**
- Install: `pip install opencv-python pyzbar`
- Check webcam permissions
- Ensure good lighting
- Click "⏭️ Skip & Browse Menu" to continue

### **Token Not Showing:**
- Verify token_generator imported
- Check order submission completed
- See console for errors

### **Menu Not Loading:**
- Verify database exists: `data/ordering_system.db`
- Check menu items in admin dashboard
- Run with fresh database: Delete `.db` file and restart

### **Payment Dialog Not Showing:**
- Close app completely
- Restart with: `python main.py`
- Clear any cache files

---

## 📁 Project Structure

```
QR_Smart_Ordering/
├── main.py                          # Main entry point
├── data/
│   ├── ordering_system.db           # SQLite database
│   ├── qr_codes/                    # Generated QR codes
│   └── images/                      # Menu images (ready for use)
├── src/
│   ├── database/db_manager.py       # Database operations
│   ├── order_system/
│   │   ├── order_manager.py         # Order & Order class
│   │   ├── token_generator.py       # Token generation
│   │   └── menu_manager.py          # Menu management
│   ├── qr_module/
│   │   ├── qr_generator.py          # QR generation
│   │   └── qr_scanner.py            # QR scanning
│   └── ui/
│       ├── dashboard.py             # Old UI (kept for backup)
│       └── student_dashboard_complete.py  # ⭐ New complete UI
├── config/
│   └── menu_config.py               # Menu configuration
└── docs/
    ├── EXACT_IMAGE_LOCATION.md      # Where to add images
    └── [other documentation]
```

---

## ✨ Key Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| QR Generation | ✅ Complete | 8 codes generated, ready in `data/qr_codes/` |
| QR Scanning | ✅ Complete | Integrated into student dashboard |
| Menu Display | ✅ Complete | Categorized with search/filter |
| Cart System | ✅ Complete | Add/remove items, quantity handling |
| Token Generation | ✅ Complete | TOK-DDMMYY-XXXX format, auto daily reset |
| Payment Selection | ✅ Complete | 4 payment methods, COD default |
| Receipt Display | ✅ Complete | Professional format with all details |
| Database | ✅ Complete | Updated schema with payment/token fields |
| Admin Dashboard | ✅ Complete | View orders, manage menu, see statistics |

---

## 🎉 You're All Set!

Your complete Smart Ordering System is ready to use. Just run:

```bash
python main.py
```

Enjoy! 🍔🎟️📱
