# USAGE GUIDE

## Quick Start

### Starting the Application
1. Open terminal/command prompt
2. Navigate to project directory:
   ```bash
   cd "C:\Users\YourName\Mini project 1\QR_Smart_Ordering"
   ```
3. Activate virtual environment (if used):
   ```bash
   venv\Scripts\activate
   ```
4. Run the application:
   ```bash
   python main.py
   ```

## Login Window

When you start the application, you'll see the login window with 4 options:

```
┌──────────────────────────────────┐
│  🎓 Classroom Smart Ordering     │
│     Select Your Role             │
│                                  │
│  [👤 Student Dashboard]          │
│  [⚙️  Admin Dashboard]           │
│  [🔲 Generate QR Codes]          │
│  [❌ Exit]                       │
└──────────────────────────────────┘
```

---

## Student Dashboard

### Accessing Student Dashboard
1. Click "👤 Student Dashboard" button
2. Enter your Student ID (e.g., STU001)
3. Click "Start New Order"

### Student Dashboard Layout

```
┌─────────────────────────────────────────────────────────┐
│              📱 Student Ordering Portal                 │
├──────────────────────┬──────────────────────────────────┤
│                      │                                  │
│   Menu Items         │    Current Order                 │
│  ├─Snacks           │                                  │
│  │ ├─Samosa ₹20    │  Student ID: [STU001]           │
│  │ └─Sandwich ₹35   │                                  │
│  ├─Main             │  [Start New Order]              │
│  │ ├─Dosa ₹40       │                                  │
│  │ └─Pizza ₹50      │  Order Items:                   │
│  └─Beverages        │  ├─Samosa x1 = ₹20             │
│    ├─Chai ₹15       │  ├─Chai x1 = ₹15               │
│    ├─Coffee ₹20     │  └─Sandwich x2 = ₹70            │
│    └─Juice ₹25      │                                  │
│                      │  Total: ₹105                    │
│                      │                                  │
│                      │  [Add Item] [Remove] [Submit]  │
│                      │                                  │
└──────────────────────┴──────────────────────────────────┘
```

### How to Place an Order

1. **Enter Student ID:**
   - Click in "Student ID" field
   - Type your Student ID (e.g., STU001)
   - Sample IDs: STU001, STU002, STU003, STU004, STU005

2. **Start New Order:**
   - Click "Start New Order" button
   - Success message appears with Order ID

3. **Select Items:**
   - **Method 1 - Manual Selection:**
     - Click on item in left menu
     - Click "Add Item" button
     - Confirm item is added to order
   
   - **Method 2 - QR Code Scanning:**
     - Click "Scan QR Code" (if available)
     - Point camera at QR code
     - Item is automatically added

4. **Review Order:**
   - View items in right panel
   - See item quantities and prices
   - Total price is calculated automatically

5. **Remove Items:**
   - Select item in order list
   - Click "Remove Item" button
   - Item is removed and total is updated

6. **Submit Order:**
   - Click "Submit Order" button
   - Confirmation message appears
   - Order is saved and marked as "Pending"

### Order Status Tracking

After submitting an order:
1. Your order enters the system as "Pending"
2. Status updates through:
   - Pending → Confirmed → Preparing → Ready → Delivered
3. You can check status by:
   - Looking at order history
   - Order ID can be used to track

### Sample Orders to Try

**Order 1:**
- Student ID: STU001
- Items: Samosa x2, Chai x1
- Total: ₹55

**Order 2:**
- Student ID: STU002
- Items: Dosa x1, Sandwich x2
- Total: ₹110

**Order 3:**
- Student ID: STU003
- Items: Chai x3, Coffee x2
- Total: ₹85

---

## Admin Dashboard

### Accessing Admin Dashboard
1. Click "⚙️ Admin Dashboard" button
2. Enter credentials:
   - **Username:** admin
   - **Password:** admin123
3. Click "Login"

### Admin Dashboard Tabs

The Admin Dashboard has 3 main tabs:

#### Tab 1: 📋 Menu Management

**View:**
```
┌──────────────────────────────────────────────┐
│  Add New Item                                │
├────────────┬────────────┬────────────────────┤
│ Item ID    │ Item001    │                    │
│ Name       │ Samosa     │                    │
│ Price      │ 20         │ Category: Snacks   │
│ [Add Item Button]                           │
├────────────────────────────────────────────┤
│ Menu Items List                              │
│ ├─Samosa - ₹20 - Snacks - Available        │
│ ├─Dosa - ₹40 - Main - Available            │
│ ├─Chai - ₹15 - Beverages - Available       │
│ └─Sandwich - ₹35 - Snacks - Available      │
└────────────────────────────────────────────┘
```

**To Add Menu Item:**
1. Fill in Item ID (e.g., FOOD009)
2. Fill in Name (e.g., Biryani)
3. Fill in Price (e.g., 60)
4. Select Category (e.g., Main)
5. Click "Add Item"
6. Success confirmation appears

**To Delete Item:**
1. Select item from list
2. Right-click or use delete button
3. Item is removed from menu

#### Tab 2: 📦 Orders

**View:**
```
┌──────────────────────────────────────────────┐
│ [Refresh Button]                             │
├──────────────────────────────────────────────┤
│ All Orders                                   │
├────────────────────┬────────┬────────────────┤
│ Order ID           │ Student│ Status │ Total│
├────────────────────┼────────┼────────┼──────┤
│ ORD_20260207143025 │ STU001 │Pending │ ₹105 │
│ ORD_20260207143456 │ STU002 │Ready   │ ₹110 │
│ ORD_20260207143789 │ STU003 │Deliver │ ₹85  │
└────────────────────┴────────┴────────┴──────┘
```

**To Update Order Status:**
1. Select order from list
2. Right-click to see status options
3. Select new status:
   - Pending
   - Confirmed
   - Preparing
   - Ready
   - Delivered
4. Status is updated immediately

**To View Order Details:**
1. Double-click on order
2. Order details panel opens
3. See all items in order
4. View order total and timestamps

#### Tab 3: 📊 Statistics

**View:**
```
┌─────────────────────────────────┐
│ System Statistics               │
├─────────────────────────────────┤
│ 📊 Total Menu Items: 8          │
│ 📦 Total Orders: 25             │
│ 👥 Total Students: 5            │
│ 💰 Total Revenue: ₹2,840        │
├─────────────────────────────────┤
│ Orders by Status:               │
│ • Pending: 3                    │
│ • Confirmed: 5                  │
│ • Preparing: 4                  │
│ • Ready: 8                      │
│ • Delivered: 5                  │
├─────────────────────────────────┤
│ Top Selling Items:              │
│ 1. Chai - 18 orders             │
│ 2. Samosa - 15 orders           │
│ 3. Sandwich - 12 orders         │
└─────────────────────────────────┘
```

### Common Admin Tasks

**Generate QR Codes:**
1. Click "Generate QR Codes" from login window
2. All items get new QR codes
3. Codes saved to `data/qr_codes/` folder
4. Print and display on food items

**Monitor Orders:**
1. Go to "Orders" tab
2. Click "Refresh" to see latest orders
3. Update status as orders are prepared
4. Track order flow from Pending to Delivered

**Manage Inventory:**
1. Go to "Menu Management" tab
2. Add new items for special days
3. Mark items as unavailable if out of stock
4. Update prices as needed

---

## Generating QR Codes

### From Login Window
1. Click "🔲 Generate QR Codes" button
2. Wait for generation to complete
3. Success message appears
4. QR codes are saved to `data/qr_codes/` folder

### Printing QR Codes
1. Navigate to `data/qr_codes/` folder
2. Open QR code images
3. Print at desired size
4. Cut and attach to food items/containers

### Using QR Codes
1. Place QR code on menu display
2. Student scans with webcam
3. Item automatically added to order
4. Quantity can be adjusted

---

## Keyboard Shortcuts

- **Ctrl+N** - New Order (Student Dashboard)
- **Ctrl+S** - Submit Order (Student Dashboard)
- **Ctrl+Q** - Quit Application
- **F5** - Refresh (Admin Dashboard)
- **Esc** - Close/Cancel

---

## Tips and Tricks

### Student Tips
- Order items you want immediately to avoid forgetting
- Check total before submitting
- Note your Student ID for tracking
- Scan QR codes for faster ordering
- Submit orders early during break time

### Admin Tips
- Update order status regularly
- Generate QR codes weekly
- Monitor top-selling items
- Remove unavailable items from menu
- Check statistics daily

---

## Troubleshooting

### Student Issues

**Issue: Can't start new order**
- Solution: Enter valid Student ID first
- Try with STU001 for testing

**Issue: Item not adding to order**
- Solution: Check if item is selected
- Ensure order is created first
- Item must be available

**Issue: Order not submitting**
- Solution: Order must have at least one item
- Check for error messages
- Try again

### Admin Issues

**Issue: Can't login to Admin Dashboard**
- Solution: Username is "admin", Password is "admin123"
- Check caps lock
- Try clearing browser cache (if using API)

**Issue: Menu item won't add**
- Solution: Item ID must be unique
- Check all fields are filled
- No special characters in ID

**Issue: Orders not showing**
- Solution: Click "Refresh" button
- Check database initialization
- Ensure orders were submitted

---

## Data Management

### Backup Database
To backup your data:
```bash
# Copy data folder to backup location
cp -r data/ data_backup/
```

### Reset System
To reset to fresh state:
```bash
# Delete existing database
rm data/ordering_system.db

# Reinitialize
python src/database/db_init.py
```

### Export Data
To export orders:
```python
# Use script to export to CSV
from src.database import Database
db = Database()
orders = db.get_all_orders()
# Save to CSV file
```

---

## Keyboard Navigation

Within the application:
- **Tab** - Move between fields
- **Enter** - Confirm/Submit
- **Arrow Keys** - Navigate lists
- **Space** - Select item
- **Delete** - Remove selected item

---

## Performance Tips

- Keep database file on local drive (not network)
- Close other applications to free RAM
- Ensure webcam has good lighting (for QR scanning)
- Defragment database periodically
- Archive old orders to maintain speed

---

## Best Practices

1. **Order Placement:**
   - Place orders during designated times
   - Avoid rush hours
   - Specify quantities clearly

2. **Status Updates:**
   - Update status regularly
   - Don't keep orders in "Pending" too long
   - Notify when order is ready

3. **Inventory Management:**
   - Remove unavailable items promptly
   - Update prices regularly
   - Add popular items to menu

4. **System Maintenance:**
   - Backup data regularly
   - Check statistics weekly
   - Generate fresh QR codes monthly

---

**Last Updated**: February 2026
