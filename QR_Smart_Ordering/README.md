# QR Code-Driven Smart Ordering Framework for Classroom Interaction

## Project Overview
This is an intelligent QR code-driven smart ordering system designed for classroom environments. It enables students to place orders (food, stationery, etc.) by scanning QR codes, with real-time order management and tracking.

## Features
- **QR Code Generation**: Create unique QR codes for each menu item
- **QR Code Scanning**: Real-time scanning and decoding via webcam
- **Order Management**: Track orders with status updates (pending, confirmed, delivered)
- **Student Dashboard**: View menu items and place orders
- **Admin Dashboard**: Manage menu items and track orders
- **Database Management**: SQLite for persistent data storage
- **Real-time Notifications**: Order status updates
- **User Authentication**: Basic login system for students and admins

## Project Structure
```
QR_Smart_Ordering/
├── src/
│   ├── qr_module/           # QR code generation and scanning
│   ├── order_system/        # Order management logic
│   ├── database/            # Database operations
│   ├── ui/                  # User interfaces
│   └── __init__.py
├── data/                    # Data files and QR codes storage
├── config/                  # Configuration files
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
└── README.md               # Documentation
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Pip package manager
- Webcam (for QR code scanning)

### Setup Steps
1. Clone or download the project
2. Navigate to project directory:
   ```bash
   cd QR_Smart_Ordering
   ```

3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Initialize the database:
   ```bash
   python src/database/db_init.py
   ```

6. Run the application:
   ```bash
   python main.py
   ```

## Usage

### For Students
1. Open the Student Dashboard
2. Browse menu items
3. Scan QR code of desired item or click to select
4. Add quantity and submit order
5. Track order status

### For Administrators
1. Login with admin credentials
2. Add/Edit/Delete menu items
3. Generate QR codes for items
4. Monitor all orders
5. Update order status

## Technology Stack
- **Backend**: Python, Flask
- **Database**: SQLite3
- **QR Processing**: qrcode, pyzbar, OpenCV
- **Frontend**: Tkinter (GUI)
- **API**: RESTful with Flask-CORS

## Requirements
- qrcode[pil] - QR code generation
- opencv-python - Computer vision for scanning
- pyzbar - QR code decoding
- flask - Web framework
- flask-cors - Cross-origin resource sharing
- Pillow - Image processing
- python-dotenv - Environment configuration
- requests - HTTP requests
- pytz - Timezone handling

## API Endpoints
- `GET /api/menu` - Get all menu items
- `GET /api/menu/<id>` - Get specific item
- `POST /api/orders` - Create new order
- `GET /api/orders/<student_id>` - Get student's orders
- `PUT /api/orders/<order_id>` - Update order status
- `GET /api/orders/status/<order_id>` - Get order status

## Database Schema
- **menu_items**: Stores food/item details
- **orders**: Stores customer orders
- **students**: Stores student information
- **order_items**: Maps items to orders
- **admin_users**: Administrator accounts

## Sample Credentials
- **Admin Username**: admin
- **Admin Password**: admin123
- **Student ID**: STU001-STU010

## Output Examples
See `OUTPUT.md` for sample run outputs and results.

## Future Enhancements
- Mobile app integration
- Payment gateway integration
- Machine learning for order recommendations
- Analytics and reporting
- Multi-canteen support
- Delivery tracking with GPS

## License
This project is for educational purposes.

## Support
For issues or questions, refer to the documentation files included in the project.
