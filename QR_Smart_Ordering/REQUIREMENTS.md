# PROJECT REQUIREMENTS DOCUMENT
# QR Code-Driven Smart Ordering Framework for Classroom Interaction

## 1. FUNCTIONAL REQUIREMENTS

### 1.1 QR Code Generation Module
- **Req 1.1.1**: Generate unique QR codes for each menu item
  - QR code should encode: Item ID, Name, and Price
  - Save QR codes as PNG images
  - Support batch generation

- **Req 1.1.2**: QR code storage and management
  - Store QR codes in organized directory structure
  - Maintain mapping between items and QR codes
  - Support QR code retrieval by item ID

### 1.2 QR Code Scanning Module
- **Req 1.2.1**: Real-time QR code scanning via webcam
  - Capture video from device camera
  - Decode QR codes in real-time
  - Display visual feedback on scanned codes

- **Req 1.2.2**: QR data parsing
  - Extract item information from QR codes
  - Parse structured data format
  - Validate decoded data

### 1.3 Menu Management System
- **Req 1.3.1**: Menu item management
  - Add/Edit/Delete menu items
  - Store item details: ID, Name, Description, Price, Category
  - Manage item availability status

- **Req 1.3.2**: Category management
  - Organize items by categories (Snacks, Main, Beverages, etc.)
  - Filter items by category
  - Support dynamic category creation

### 1.4 Order Management System
- **Req 1.4.1**: Order creation and submission
  - Create new orders with unique order IDs
  - Add/remove items from orders
  - Calculate order totals automatically

- **Req 1.4.2**: Order status tracking
  - Track order status: Pending → Confirmed → Preparing → Ready → Delivered
  - Timestamp tracking (created_at, updated_at)
  - Support order cancellation

- **Req 1.4.3**: Order history and retrieval
  - Retrieve orders by Order ID
  - Retrieve orders by Student ID
  - Support admin view of all orders
  - Detailed order information with items list

### 1.5 Student Features
- **Req 1.5.1**: Student Dashboard
  - View available menu items
  - Place orders by scanning QR codes or manual selection
  - Track order status
  - View order history
  - Manage current order (add/remove items)

- **Req 1.5.2**: Order tracking
  - Real-time order status updates
  - Estimated preparation time
  - Notification system for order readiness

### 1.6 Admin Features
- **Req 1.6.1**: Admin Dashboard
  - Manage menu items (CRUD operations)
  - View all orders with status
  - Update order status
  - Generate QR codes for items

- **Req 1.6.2**: Admin reporting
  - View system statistics
  - Total orders, revenue, popular items
  - Order status distribution
  - Student ordering patterns

### 1.7 Database Requirements
- **Req 1.7.1**: Data persistence
  - Store menu items with all details
  - Store student information
  - Store order information and history
  - Store admin user credentials

- **Req 1.7.2**: Database operations
  - CRUD operations for all entities
  - Transaction support
  - Data integrity and validation
  - Foreign key relationships

### 1.8 Authentication & Security
- **Req 1.8.1**: Admin authentication
  - Username/password login for admins
  - Session management
  - Basic security for admin functions

- **Req 1.8.2**: Student identification
  - Student ID based identification
  - No password required for students
  - Order tracking by student ID

## 2. NON-FUNCTIONAL REQUIREMENTS

### 2.1 Performance
- QR code generation: < 2 seconds per code
- QR code scanning: Real-time (< 500ms)
- Database operations: < 1 second
- UI responsiveness: < 200ms for user actions

### 2.2 Scalability
- Support for 100+ menu items
- Support for 1000+ students
- Support for 10000+ orders
- Batch QR code generation

### 2.3 Reliability
- Data backup and recovery
- Error handling and logging
- Graceful failure handling
- Database integrity

### 2.4 Usability
- Intuitive user interface
- Clear navigation
- Visual feedback for actions
- Helpful error messages

### 2.5 Maintainability
- Clean code structure
- Proper documentation
- Modular design
- Version control ready

## 3. TECHNICAL REQUIREMENTS

### 3.1 Technology Stack
- **Language**: Python 3.8+
- **GUI Framework**: Tkinter
- **Database**: SQLite3
- **QR Processing**: qrcode, pyzbar, opencv-python
- **Web Framework**: Flask (optional for API)
- **APIs**: RESTful for external integration

### 3.2 File Structure
```
QR_Smart_Ordering/
├── src/
│   ├── qr_module/
│   │   ├── qr_generator.py
│   │   ├── qr_scanner.py
│   │   └── __init__.py
│   ├── order_system/
│   │   ├── order_manager.py
│   │   ├── menu_manager.py
│   │   └── __init__.py
│   ├── database/
│   │   ├── db_manager.py
│   │   ├── db_init.py
│   │   └── __init__.py
│   └── ui/
│       ├── dashboard.py
│       └── __init__.py
├── data/
│   ├── ordering_system.db
│   └── qr_codes/
├── config/
├── main.py
├── demo.py
└── requirements.txt
```

### 3.3 Database Schema

#### menu_items Table
- item_id (TEXT, PRIMARY KEY)
- name (TEXT)
- description (TEXT)
- price (REAL)
- category (TEXT)
- available (BOOLEAN)
- created_at (TIMESTAMP)

#### students Table
- student_id (TEXT, PRIMARY KEY)
- name (TEXT)
- email (TEXT)
- class (TEXT)
- created_at (TIMESTAMP)

#### orders Table
- order_id (TEXT, PRIMARY KEY)
- student_id (TEXT, FOREIGN KEY)
- status (TEXT)
- total_price (REAL)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

#### order_items Table
- id (INTEGER, PRIMARY KEY)
- order_id (TEXT, FOREIGN KEY)
- item_id (TEXT, FOREIGN KEY)
- item_name (TEXT)
- price (REAL)
- quantity (INTEGER)

#### admin_users Table
- admin_id (TEXT, PRIMARY KEY)
- username (TEXT, UNIQUE)
- password (TEXT)
- email (TEXT)
- created_at (TIMESTAMP)

## 4. USE CASES

### UC1: Student Places Order
1. Student opens application
2. Enters Student ID
3. Creates new order
4. Scans QR codes or selects items manually
5. Adds items to order with quantities
6. Views order summary and total
7. Submits order
8. Receives order confirmation with order ID
9. Can track order status

### UC2: Admin Manages Menu
1. Admin logs in with credentials
2. Opens Admin Dashboard
3. Views current menu items
4. Can add new items (Item ID, Name, Price, Category)
5. Can edit item details
6. Can delete items
7. Can toggle item availability
8. Can generate QR codes for items
9. Changes are saved to database

### UC3: Admin Tracks Orders
1. Admin opens Order Management tab
2. Views all orders with status
3. Can filter orders by status
4. Can view order details (items, total)
5. Can update order status
6. Can mark order as delivered
7. Views real-time order statistics

### UC4: QR Code Generation
1. Admin selects "Generate QR Codes"
2. System generates QR codes for all menu items
3. QR codes are saved to data directory
4. Admin receives success confirmation
5. QR codes can be printed and displayed

### UC5: Student Scans QR Code
1. Student selects "Scan QR Code" option
2. Webcam window opens
3. Student scans QR code of desired item
4. System detects and decodes QR code
5. Item is automatically added to order
6. Quantity can be adjusted
7. Multiple items can be scanned

## 5. CONSTRAINTS

- Must run on Windows/Linux/Mac
- Must work offline (local database)
- QR code format must be consistent
- Order IDs must be unique
- Support for multiple concurrent orders
- Camera required for scanning (optional)
- Minimum Python 3.8 required

## 6. ASSUMPTIONS

- Each student has unique Student ID
- Admin credentials are pre-configured
- Items are identified by Item ID
- One item can be ordered multiple times
- Orders cannot be edited after submission
- Prices are in Indian Rupees (₹)
- System runs in single classroom environment

## 7. SUCCESS CRITERIA

- ✓ QR codes generated successfully for all items
- ✓ QR codes can be scanned and decoded
- ✓ Students can place orders via dashboard
- ✓ Admin can manage menu items
- ✓ Orders are stored with correct details
- ✓ Order status can be tracked
- ✓ System statistics are accurate
- ✓ Database persists data across sessions
- ✓ User interface is responsive
- ✓ All error cases are handled gracefully

## 8. FUTURE ENHANCEMENTS

- Mobile app for students
- Payment gateway integration
- SMS/Email notifications
- Analytics and reporting
- Multi-canteen support
- Delivery person tracking
- AI-based recommendations
- Voice-based ordering
- Loyalty points system
- Feedback and ratings

---
**Document Version**: 1.0
**Last Updated**: February 2026
