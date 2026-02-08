"""
Main Application Entry Point
"""
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from database import Database
from order_system import OrderManager, MenuManager
from qr_module import QRCodeGenerator, QRCodeScanner
from ui import AdminUI
from ui.student_dashboard_complete import StudentDashboardComplete as StudentUI


class LoginWindow:
    """Login window for selecting user role"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Smart Ordering System - Login")
        self.root.geometry("400x300")
        self.root.configure(bg="lightblue")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup login UI"""
        # Title
        title = tk.Label(self.root, text="🎓 Classroom Smart Ordering", 
                        font=("Arial", 18, "bold"), bg="lightblue")
        title.pack(pady=20)
        
        subtitle = tk.Label(self.root, text="Select Your Role", 
                           font=("Arial", 12), bg="lightblue")
        subtitle.pack(pady=10)
        
        # Frame for buttons
        frame = tk.Frame(self.root, bg="lightblue")
        frame.pack(pady=30)
        
        # Student Button
        student_btn = tk.Button(frame, text="👤 Student Dashboard", 
                               command=self.open_student, 
                               font=("Arial", 12), width=20, height=2, bg="green", fg="white")
        student_btn.pack(pady=10)
        
        # Admin Button
        admin_btn = tk.Button(frame, text="⚙️ Admin Dashboard", 
                             command=self.open_admin, 
                             font=("Arial", 12), width=20, height=2, bg="orange", fg="white")
        admin_btn.pack(pady=10)
        
        # Generate QR Button
        qr_btn = tk.Button(frame, text="🔲 Generate QR Codes", 
                          command=self.generate_qr_codes, 
                          font=("Arial", 12), width=20, height=2, bg="blue", fg="white")
        qr_btn.pack(pady=10)
        
        # Exit Button
        exit_btn = tk.Button(frame, text="❌ Exit", 
                            command=self.root.quit, 
                            font=("Arial", 12), width=20, bg="red", fg="white")
        exit_btn.pack(pady=10)
    
    def open_student(self):
        """Open student dashboard"""
        new_window = tk.Toplevel(self.root)
        StudentUI(new_window, menu_manager, order_manager, db)
    
    def open_admin(self):
        """Open admin dashboard with login"""
        login_root = tk.Toplevel(self.root)
        login_root.title("Admin Login")
        login_root.geometry("300x150")
        
        ttk.Label(login_root, text="Username:").pack(pady=5)
        username = ttk.Entry(login_root)
        username.pack(pady=5)
        
        ttk.Label(login_root, text="Password:").pack(pady=5)
        password = ttk.Entry(login_root, show="*")
        password.pack(pady=5)
        
        def login():
            if db.verify_admin(username.get(), password.get()):
                login_root.destroy()
                admin_window = tk.Toplevel(self.root)
                AdminUI(admin_window, menu_manager, order_manager, db)
            else:
                messagebox.showerror("Error", "Invalid credentials")
        
        ttk.Button(login_root, text="Login", command=login).pack(pady=10)
    
    def generate_qr_codes(self):
        """Generate QR codes for menu items"""
        qr_gen = QRCodeGenerator()
        items = db.get_all_menu_items()
        
        if not items:
            messagebox.showwarning("Warning", "No menu items to generate QR codes for")
            return
        
        qr_gen.generate_batch_qr_codes(items)
        messagebox.showinfo("Success", f"Generated {len(items)} QR codes!")


def initialize_sample_data():
    """Initialize database with sample data"""
    print("\n" + "="*60)
    print("🎓 CLASSROOM SMART ORDERING SYSTEM - INITIALIZATION")
    print("="*60)
    
    # Initialize database
    print("\n[1/5] Initializing database...")
    db.initialize_database()
    
    # Add sample students
    print("[2/5] Adding sample students...")
    students = [
        ("STU001", "Raj Kumar", "raj@class.com", "10A"),
        ("STU002", "Priya Singh", "priya@class.com", "10A"),
        ("STU003", "Amit Patel", "amit@class.com", "10A"),
        ("STU004", "Neha Verma", "neha@class.com", "10B"),
        ("STU005", "Vikram sharma", "vikram@class.com", "10B"),
    ]
    
    for student in students:
        db.save_student(*student)
    print(f"   ✓ Added {len(students)} students")
    
    # Add sample menu items
    print("[3/5] Adding menu items...")
    menu_items = [
        ("FOOD001", "Samosa", "Crispy potato samosa", 20, "Snacks"),
        ("FOOD002", "Idli", "Soft and fluffy idli", 30, "Main"),
        ("FOOD003", "Dosa", "Crispy dosa with chutney", 40, "Main"),
        ("FOOD004", "Chai", "Hot Indian tea", 15, "Beverages"),
        ("FOOD005", "Coffee", "Black coffee", 20, "Beverages"),
        ("FOOD006", "Juice", "Fresh orange juice", 25, "Beverages"),
        ("FOOD007", "Sandwich", "Veg sandwich", 35, "Snacks"),
        ("FOOD008", "Pizza", "Cheese pizza slice", 50, "Main"),
    ]
    
    for item in menu_items:
        menu_manager.add_menu_item(*item)
    print(f"   ✓ Added {len(menu_items)} menu items")
    
    # Add admin user
    print("[4/5] Adding admin user...")
    db.add_admin("ADMIN001", "admin", "admin123", "admin@school.com")
    print("   ✓ Admin user added (Username: admin, Password: admin123)")
    
    # Generate QR codes
    print("[5/5] Generating QR codes...")
    qr_gen = QRCodeGenerator()
    items = db.get_all_menu_items()
    qr_gen.generate_batch_qr_codes(items)
    print(f"   ✓ Generated {len(items)} QR codes")
    
    print("\n" + "="*60)
    print("✅ INITIALIZATION COMPLETE!")
    print("="*60 + "\n")
    
    # Print system statistics
    print("📊 SYSTEM STATISTICS:")
    print("-"*60)
    stats = db.get_statistics()
    print(f"   • Menu Items: {stats['menu_items']}")
    print(f"   • Students: {stats['total_students']}")
    print(f"   • Total Orders: {stats['total_orders']}")
    print(f"   • Total Revenue: ₹{stats['total_revenue']}")
    print("-"*60 + "\n")


# Initialize components
print("\n🚀 Initializing Smart Ordering System...")
db = Database("data/ordering_system.db")
menu_manager = MenuManager(db)
order_manager = OrderManager(db)

# Check if database exists
import os
if not os.path.exists("data/ordering_system.db"):
    initialize_sample_data()
else:
    print("✓ Database already initialized")
    menu_manager.load_menu_to_memory()

# Print available menu items
print("\n📋 AVAILABLE MENU ITEMS:")
print("-"*60)
items = menu_manager.get_available_items()
categories = {}
for item in items:
    cat = item.get('category', 'Other')
    if cat not in categories:
        categories[cat] = []
        print(f"\n{cat}:")
    print(f"   • {item['name']} - ₹{item['price']} ({item['item_id']})")
print("-"*60 + "\n")

if __name__ == "__main__":
    print("🎯 Launching GUI Application...\n")
    root = tk.Tk()
    login_window = LoginWindow(root)
    root.mainloop()
