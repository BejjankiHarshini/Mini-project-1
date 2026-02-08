"""
Flask Web Server for QR-based Menu Ordering System
Serves menu with images and handles online orders
"""

from flask import Flask, render_template, request, jsonify, session, send_from_directory, url_for
from src.database.db_manager import Database
from src.order_system.token_generator import TokenGenerator
import os
import sys
from datetime import datetime
from src.qr_module.qr_generator import QRCodeGenerator
import socket
from flask import Flask, jsonify # (existing imports)
# --- STEP 1: Import the tunnel tool ---
# Run 'pip install flask-ngrok' in your terminal first!
from flask_ngrok import run_with_ngrok
server_url=QRCodeGenerator.get_server_url()
print(f"[INFO] Server URL: {server_url}")

app = Flask(__name__, template_folder='templates')
app.secret_key = 'smart_ordering_system_secret_2026'

# Initialize components
db_manager = Database()
db_manager.initialize_database()

# Verify database has items
items_check = db_manager.get_all_menu_items()
print(f"\n[INFO] Database initialized with {len(items_check)} menu items")

if len(items_check) == 0:
    print("[WARNING] Database is empty! Run: python final_setup.py")
else:
    print(f"[SUCCESS] Menu items ready for serving")
    cats = {}
    for item in items_check:
        cat = item.get('category', 'Other')
        cats[cat] = cats.get(cat, 0) + 1
    print(f"[INFO] Categories: {cats}")

token_generator = TokenGenerator(db_manager)

# Configuration
MENU_IMAGE_PATH = "data/images/menu.png"
DATA_FOLDER = "data"
IMAGES_FOLDER = os.path.join(DATA_FOLDER, "images")

# Ensure folders exist
os.makedirs(IMAGES_FOLDER, exist_ok=True)


@app.route('/')
def index():
    """Home page with menu and ordering interface"""
    try:
        # Get menu items
        items = db_manager.get_all_menu_items()
        print(f"[DEBUG] Total items loaded: {len(items)}")
        
        if not items:
            print("[WARNING] No menu items found in database!")
            # Try to load from database directly
            try:
                conn = db_manager.get_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM menu_items")
                raw_items = cursor.fetchall()
                print(f"[DEBUG] Raw database items: {len(raw_items)}")
                for row in raw_items[:5]:
                    print(f"[DEBUG] Sample item: {row}")
            except Exception as db_error:
                print(f"[ERROR] Database connection error: {db_error}")
        
        # Group by category
        categories = {}
        for item in items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)
        
        print(f"[DEBUG] Categories: {list(categories.keys())}")
        print(f"[DEBUG] Category counts: {[(cat, len(items)) for cat, items in categories.items()]}")
        
        # Check if menu image exists
        menu_image_exists = os.path.exists(MENU_IMAGE_PATH)
        menu_image_url = f"/data/images/menu.png" if menu_image_exists else None
        
        print(f"[DEBUG] Menu image exists: {menu_image_exists}")
        
        # Initialize cart in session if not exists
        if 'cart' not in session:
            session['cart'] = {}
        
        return render_template('menu.html', 
                             categories=categories, 
                             menu_image_exists=menu_image_exists,
                             menu_image_url=menu_image_url,
                             total_items=len(items))
    except Exception as e:
        print(f"[ERROR] Error loading menu: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@app.route('/data/<path:filepath>')
def serve_data(filepath):
    """Serve files from data folder"""
    try:
        return send_from_directory('data', filepath)
    except Exception as e:
        return jsonify({"error": "File not found"}), 404


@app.route('/api/menu')
def api_menu():
    """API endpoint to get menu items as JSON"""
    try:
        items = db_manager.get_all_menu_items()
        
        categories = {}
        for item in items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)
        
        return jsonify({
            "success": True,
            "categories": categories,
            "total_items": len(items)
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/add-to-cart', methods=['POST'])
def add_to_cart():
    """Add item to shopping cart"""
    try:
        data = request.json
        item_id = str(data.get('item_id'))
        item_name = data.get('name')
        item_price = float(data.get('price'))
        
        if 'cart' not in session:
            session['cart'] = {}
        
        # Add or update item in cart
        if item_id in session['cart']:
            session['cart'][item_id]['qty'] += 1
        else:
            session['cart'][item_id] = {
                'name': item_name,
                'price': item_price,
                'qty': 1
            }
        
        session.modified = True
        
        return jsonify({
            "success": True,
            "message": f"Added {item_name} to cart",
            "cart_size": len(session['cart'])
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route('/api/remove-from-cart', methods=['POST'])
def remove_from_cart():
    """Remove item from shopping cart"""
    try:
        data = request.json
        item_id = str(data.get('item_id'))
        
        if 'cart' in session and item_id in session['cart']:
            del session['cart'][item_id]
            session.modified = True
        
        return jsonify({"success": True, "message": "Item removed from cart"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route('/api/get-cart')
def get_cart():
    """Get current cart contents and total"""
    try:
        cart = session.get('cart', {})
        total = sum(item['price'] * item['qty'] for item in cart.values())
        
        return jsonify({
            "success": True,
            "cart": cart,
            "total": total,
            "item_count": len(cart)
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route('/api/checkout', methods=['POST'])
def checkout():
    """Process checkout and create order"""
    try:
        data = request.json
        student_id = data.get('student_id', 'ONLINE')
        payment_method = data.get('payment_method', 'Cash on Delivery')
        
        cart = session.get('cart', {})
        
        if not cart:
            return jsonify({"success": False, "error": "Cart is empty"}), 400
        
        # Calculate total
        total_price = sum(item['price'] * item['qty'] for item in cart.values())
        
        # Generate order ID
        order_id = db_manager.generate_order_id()
        
        # Generate token (now returns token and serial number)
        token_number, serial_number = token_generator.generate_token()
        
        # Create order object (using dict for simplicity)
        class Order:
            pass
        
        order = Order()
        order.order_id = order_id
        order.student_id = student_id
        order.token_number = token_number
        order.status = 'Pending'
        order.total_price = total_price
        order.payment_method = payment_method
        order.payment_status = 'Pending'
        order.items = []
        
        # Add items to order
        for item_id, item in cart.items():
            order.items.append({
                'item_id': item_id,
                'name': item['name'],
                'price': item['price'],
                'quantity': item['qty']
            })
        
        # Save order to database
        db_manager.save_order(order)
        
        # Clear cart
        session['cart'] = {}
        session.modified = True
        
        # Format message
        message = f"Your Order is Placed\nYour Token Number is: {token_number}"
        
        return jsonify({
            "success": True,
            "order_id": order_id,
            "token_number": token_number,
            "serial_number": serial_number,
            "message": message,
            "total": total_price
        })
    except Exception as e:
        print(f"[ERROR] Checkout error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/receipt/<order_id>')
def receipt(order_id):
    """Display order receipt"""
    try:
        # Get order details
        order = db_manager.get_order_details(order_id)
        
        if not order:
            return render_template('error.html', error="Order not found. Please try placing a new order."), 404
        
        # Get order items - ensure proper dict structure
        items = order.get('items', [])
        
        # Convert items to ensure they're clean dicts
        clean_items = []
        for item in items:
            clean_items.append({
                'item_name': item.get('item_name', item.get('name', '')),
                'price': float(item.get('price', 0)),
                'quantity': int(item.get('quantity', item.get('qty', 1)))
            })
        
        # Calculate total
        total_amount = order.get('total_price', 0)
        if not total_amount and clean_items:
            total_amount = sum(item['price'] * item['quantity'] for item in clean_items)
        
        # Format timestamp
        timestamp = order.get('created_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        
        return render_template('receipt.html',
                             order_id=order_id,
                             student_id=order.get('student_id', 'N/A'),
                             token_number=order.get('token_number', 'N/A'),
                             timestamp=timestamp,
                             payment_method=order.get('payment_method', 'Cash on Delivery'),
                             items=clean_items,
                             total_amount=total_amount)
    except Exception as e:
        print(f"[ERROR] Receipt error: {e}")
        import traceback
        traceback.print_exc()
        # Return error page instead of JSON
        error_msg = str(e).replace('\\', '/')
        return render_template('error.html', error=f"Error loading receipt: {error_msg}"), 500


@app.route('/api/clear-cart', methods=['POST'])
def clear_cart():
    """Clear shopping cart"""
    try:
        session['cart'] = {}
        session.modified = True
        return jsonify({"success": True, "message": "Cart cleared"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Server error"}), 500


# if __name__ == '__main__':
#     qr=QRCodeGenerator()
#     # This generates a general QR code for the main menu
#     qr.generate_qr_code("/", item_name="MainMenu", item_data="http://192.168.1.42:5000")
#     server_url=qr.get_server_url()
#     print(f"[INFO] Access the server at: {server_url}")
#     print("[INFO] Scan QR code to access from mobile")
# app.run(debug=True, host='0.0.0.0', port=5000)
# if __name__ == '__main__':
    # Use the IP address that showed up in your successful diagnostic
    local_ip = "192.168.1.42" 
    server_url = f"http://{local_ip}:5000"
    
    # Initialize your QR generator
    qr = QRCodeGenerator()
    
    # Generate the QR code using your local IP
    qr.generate_qr_code("/", item_name="MainMenu", item_data=server_url)
    
    print("-" * 30)
    print(f"SUCCESS: Server is starting!")
    print(f"Scan the QR code to reach: {server_url}")
    print("-" * 30)

    # Run the server on all network interfaces
    app.run(debug=True, host='0.0.0.0', port=5000)
if __name__ == '__main__':
    # Using your confirmed IPv4 address
    local_ip = "192.168.1.42" 
    server_url = f"http://{local_ip}:5000"
    
    qr = QRCodeGenerator()
    
    # This ensures the QR code points to your laptop's IP
    qr.generate_qr_code("/", item_name="MainMenu", item_data=server_url)
    
    print("-" * 30)
    print(f"SUCCESS: Scan the QR code to access: {server_url}")
    print("-" * 30)

    # Keep this exactly as is - it opens the 'doors' for your phone
    app.run(debug=True, host='0.0.0.0', port=5000)
def get_my_ip():
    """This function detects the IP address of the laptop on the current Wi-Fi"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # It doesn't actually send data; it just checks how it would talk to the internet
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

if __name__ == '__main__':
    # 1. Automatically get the current IP (updates every time you change Wi-Fi)
    current_ip = get_my_ip()
    
    # 2. Build the server URL dynamically
    server_url = f"http://{current_ip}:5000"
    
    # 3. Create the QR generator object
    qr = QRCodeGenerator()
    
    # 4. Generate the QR code with the FRESH IP address
    # This ensures the QR code always points to the right place
    qr.generate_qr_code("/", item_name="MainMenu", item_data=server_url)
    
    print("\n" + "="*40)
    print(f" NETWORK DETECTED: {current_ip}")
    print(f" SCAN QR TO OPEN:  {server_url}")
    print("="*40 + "\n")
    
    # 5. Start the server
    app.run(debug=True, host='0.0.0.0', port=5000)
    