import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from database import Database
from order_system import MenuManager, OrderManager
from qr_module import QRCodeGenerator

def demo_application():
    """Demonstrate the application features"""
    
    print("\n" + "="*70)
    print("🎓 CLASSROOM SMART ORDERING SYSTEM - DEMO")
    print("="*70 + "\n")
    
    # Initialize
    db = Database("data/demo_ordering_system.db")
    menu_manager = MenuManager(db)
    order_manager = OrderManager(db)
    qr_gen = QRCodeGenerator()
    
    # Initialize database
    print("[STEP 1] Initializing Database...")
    print("-" * 70)
    db.initialize_database()
    
    # Add students
    print("\n[STEP 2] Adding Students to System...")
    print("-" * 70)
    students = [
        ("STU001", "Raj Kumar", "raj@class.com", "10A"),
        ("STU002", "Priya Singh", "priya@class.com", "10A"),
        ("STU003", "Amit Patel", "amit@class.com", "10A"),
    ]
    
    for student in students:
        db.save_student(*student)
        print(f"✓ Added student: {student[1]} ({student[0]})")
    
    # Add menu items
    print("\n[STEP 3] Adding Menu Items...")
    print("-" * 70)
    menu_items = [
        ("FOOD001", "Samosa", "Crispy potato samosa", 20, "Snacks"),
        ("FOOD002", "Chai", "Hot Indian tea", 15, "Beverages"),
        ("FOOD003", "Dosa", "Crispy dosa with chutney", 40, "Main"),
        ("FOOD004", "Sandwich", "Veg sandwich", 35, "Snacks"),
        ("FOOD005", "Coffee", "Black coffee", 20, "Beverages"),
    ]
    
    for item in menu_items:
        menu_manager.add_menu_item(*item)
    
    # Generate QR Codes
    print("\n[STEP 4] Generating QR Codes...")
    print("-" * 70)
    items = db.get_all_menu_items()
    qr_gen.generate_batch_qr_codes(items)
    
    # Add admin
    print("\n[STEP 5] Creating Admin User...")
    print("-" * 70)
    db.add_admin("ADMIN001", "admin", "admin123", "admin@school.com")
    print("✓ Admin created: admin / admin123")
    
    # Create orders
    print("\n[STEP 6] Creating Sample Orders...")
    print("-" * 70)
    
    # Order 1 - Student STU001
    print("\n📦 Order 1 - Student: Raj Kumar (STU001)")
    order1 = order_manager.create_order("STU001")
    order1.add_item("FOOD001", "Samosa", 20, 2)
    order1.add_item("FOOD002", "Chai", 15, 1)
    order1.calculate_total()
    order_manager.submit_order(order1.order_id)
    print(f"   Items: Samosa x2, Chai x1")
    print(f"   Total: ₹{order1.total_price}")
    
    # Order 2 - Student STU002
    print("\n📦 Order 2 - Student: Priya Singh (STU002)")
    order2 = order_manager.create_order("STU002")
    order2.add_item("FOOD003", "Dosa", 40, 1)
    order2.add_item("FOOD004", "Sandwich", 35, 2)
    order2.calculate_total()
    order_manager.submit_order(order2.order_id)
    print(f"   Items: Dosa x1, Sandwich x2")
    print(f"   Total: ₹{order2.total_price}")
    
    # Order 3 - Student STU003
    print("\n📦 Order 3 - Student: Amit Patel (STU003)")
    order3 = order_manager.create_order("STU003")
    order3.add_item("FOOD002", "Chai", 15, 3)
    order3.add_item("FOOD005", "Coffee", 20, 2)
    order3.calculate_total()
    order_manager.submit_order(order3.order_id)
    print(f"   Items: Chai x3, Coffee x2")
    print(f"   Total: ₹{order3.total_price}")
    
    # Display all orders
    print("\n[STEP 7] Retrieving All Orders...")
    print("-" * 70)
    all_orders = db.get_all_orders()
    print(f"\n{'Order ID':<25} {'Student':<15} {'Status':<15} {'Total (₹)':<10}")
    print("-" * 70)
    for order in all_orders:
        print(f"{order['order_id']:<25} {order['student_id']:<15} {order['status']:<15} {order['total_price']:<10}")
    
    # Display menu items
    print("\n[STEP 8] Displaying Menu Items...")
    print("-" * 70)
    items = db.get_all_menu_items()
    print(f"\n{'Item ID':<12} {'Name':<20} {'Price (₹)':<12} {'Category':<15}")
    print("-" * 70)
    for item in items:
        print(f"{item['item_id']:<12} {item['name']:<20} {item['price']:<12} {item['category']:<15}")
    
    # Display statistics
    print("\n[STEP 9] System Statistics...")
    print("-" * 70)
    stats = db.get_statistics()
    print(f"\n📊 Statistics Summary:")
    print(f"   • Total Menu Items: {stats['menu_items']}")
    print(f"   • Total Students: {stats['total_students']}")
    print(f"   • Total Orders: {stats['total_orders']}")
    print(f"   • Total Revenue: ₹{stats['total_revenue']}")
    
    # Update order status
    print("\n[STEP 10] Updating Order Status...")
    print("-" * 70)
    if all_orders:
        order_id = all_orders[0]['order_id']
        db.update_order_status(order_id, "confirmed")
        print(f"✓ Order {order_id} status updated to: confirmed")
        
        db.update_order_status(order_id, "preparing")
        print(f"✓ Order {order_id} status updated to: preparing")
        
        db.update_order_status(order_id, "ready")
        print(f"✓ Order {order_id} status updated to: ready")
    
    # Get student orders
    print("\n[STEP 11] Retrieving Student-Specific Orders...")
    print("-" * 70)
    student_orders = db.get_student_orders("STU001")
    print(f"\nOrders for Student STU001 (Raj Kumar):")
    print(f"{'Order ID':<25} {'Status':<15} {'Total (₹)':<10}")
    print("-" * 70)
    for order in student_orders:
        print(f"{order['order_id']:<25} {order['status']:<15} {order['total_price']:<10}")
    
    # Parse QR data
    print("\n[STEP 12] QR Code Data Parsing...")
    print("-" * 70)
    qr_data = "ITEM_ID:FOOD001|NAME:Samosa|PRICE:20"
    from qr_module import QRCodeScanner
    scanner = QRCodeScanner()
    parsed = scanner.parse_qr_data(qr_data)
    print(f"\nRaw QR Data: {qr_data}")
    print(f"Parsed Data:")
    for key, value in parsed.items():
        print(f"   {key}: {value}")
    
    # Final summary
    print("\n" + "="*70)
    print("✅ DEMO COMPLETED SUCCESSFULLY!")
    print("="*70)
    print("\n📁 Generated Files:")
    print("   • Database: data/demo_ordering_system.db")
    print("   • QR Codes: data/qr_codes/")
    print("\n🎯 Next Steps:")
    print("   1. Run: python main.py (to launch GUI)")
    print("   2. Use: python src/database/db_init.py (to initialize fresh database)")
    print("   3. Create orders using Student Dashboard")
    print("   4. Track orders using Admin Dashboard")
    print("   5. Generate and scan QR codes for items")
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    demo_application()
