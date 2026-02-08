"""
Enhanced Student Dashboard with Payment Options and Token Generation
"""
import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add parent directories to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from order_system.token_generator import TokenGenerator


class StudentDashboardEnhanced:
    """Enhanced Student Dashboard with Payment and Token"""
    
    def __init__(self, root, menu_manager, order_manager, db, menu_loader):
        self.root = root
        self.menu_manager = menu_manager
        self.order_manager = order_manager
        self.db = db
        self.menu_loader = menu_loader
        self.token_gen = TokenGenerator(db)
        
        self.current_order = None
        self.current_student = None
        self.payment_method = "Cash on Delivery"
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup enhanced student UI"""
        self.root.title("🍔 College Canteen Smart Ordering System")
        self.root.geometry("1100x750")
        self.root.configure(bg="lightblue")
        
        # Header
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="🎓 COLLEGE CANTEEN ORDERING PORTAL", 
                 font=("Arial", 18, "bold")).pack(side=tk.LEFT)
        
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Menu
        left_panel = ttk.LabelFrame(main_container, text="📋 MENU ITEMS", padding=10)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Category filter
        cat_frame = ttk.Frame(left_panel)
        cat_frame.pack(fill=tk.X, pady=5)
        ttk.Label(cat_frame, text="Select Category:").pack(side=tk.LEFT)
        self.category_var = tk.StringVar()
        categories = self.menu_loader.get_all_categories()
        category_combo = ttk.Combobox(cat_frame, textvariable=self.category_var, 
                                      values=categories, state="readonly", width=20)
        category_combo.pack(side=tk.LEFT, padx=5)
        category_combo.bind("<<ComboboxSelected>>", self.filter_menu)
        if categories:
            category_combo.current(0)
            self.filter_menu(None)
        
        # Menu tree
        tree_frame = ttk.Frame(left_panel)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.menu_tree = ttk.Treeview(tree_frame, columns=("Price", "Description"), 
                                      height=20, yscrollcommand=scrollbar.set)
        self.menu_tree.column("#0", width=150)
        self.menu_tree.column("Price", width=60)
        self.menu_tree.column("Description", width=200)
        
        self.menu_tree.heading("#0", text="Item")
        self.menu_tree.heading("Price", text="Price (₹)")
        self.menu_tree.heading("Description", text="Description")
        
        self.menu_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.menu_tree.yview)
        
        # Quantity input
        qty_frame = ttk.Frame(left_panel)
        qty_frame.pack(fill=tk.X, pady=5)
        ttk.Label(qty_frame, text="Quantity:").pack(side=tk.LEFT)
        self.qty_var = tk.IntVar(value=1)
        ttk.Spinbox(qty_frame, from_=1, to=10, textvariable=self.qty_var, width=5).pack(side=tk.LEFT, padx=5)
        ttk.Button(qty_frame, text="➕ Add to Cart", command=self.add_to_cart).pack(side=tk.LEFT)
        
        # Right panel - Order summary
        right_panel = ttk.LabelFrame(main_container, text="🛒 ORDER SUMMARY", padding=10)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        # Student info
        student_frame = ttk.LabelFrame(right_panel, text="Student Info", padding=5)
        student_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(student_frame, text="Student ID:").pack()
        self.student_id_entry = ttk.Entry(student_frame, width=20)
        self.student_id_entry.pack(pady=2)
        
        ttk.Label(student_frame, text="(e.g., STU001, STU002)").pack(font=("Arial", 8))
        
        ttk.Button(student_frame, text="🔄 Start New Order", 
                   command=self.create_new_order).pack(pady=5)
        
        # Cart items
        cart_frame = ttk.LabelFrame(right_panel, text="Cart Items", padding=5)
        cart_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar2 = ttk.Scrollbar(cart_frame)
        scrollbar2.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.cart_tree = ttk.Treeview(cart_frame, columns=("Qty", "Total"), 
                                      height=10, yscrollcommand=scrollbar2.set)
        self.cart_tree.column("#0", width=120)
        self.cart_tree.column("Qty", width=40)
        self.cart_tree.column("Total", width=80)
        
        self.cart_tree.heading("#0", text="Item")
        self.cart_tree.heading("Qty", text="Qty")
        self.cart_tree.heading("Total", text="Total (₹)")
        
        self.cart_tree.pack(fill=tk.BOTH, expand=True)
        scrollbar2.config(command=self.cart_tree.yview)
        
        ttk.Button(cart_frame, text="❌ Remove Selected", 
                   command=self.remove_from_cart).pack(pady=5)
        
        # Total and Payment
        total_frame = ttk.LabelFrame(right_panel, text="Price & Payment", padding=5)
        total_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(total_frame, text="Subtotal:").pack(anchor=tk.W)
        ttk.Label(total_frame, text="₹0.00", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        
        ttk.Label(total_frame, text="Tax (0%):").pack(anchor=tk.W)
        ttk.Label(total_frame, text="₹0.00", font=("Arial", 10)).pack(anchor=tk.W)
        
        ttk.Separator(total_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        total_label_frame = ttk.Frame(total_frame)
        total_label_frame.pack(fill=tk.X)
        ttk.Label(total_label_frame, text="TOTAL:", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        ttk.Label(total_label_frame, text="₹0.00", font=("Arial", 14, "bold", "underline")).pack(side=tk.RIGHT)
        
        # Payment Method Selection
        payment_frame = ttk.LabelFrame(right_panel, text="💳 Payment Method", padding=5)
        payment_frame.pack(fill=tk.X, pady=5)
        
        self.payment_var = tk.StringVar(value="Cash on Delivery")
        
        ttk.Radiobutton(payment_frame, text="💰 Cash on Delivery (Default)", 
                       variable=self.payment_var, value="Cash on Delivery",
                       command=self.update_payment_method).pack(anchor=tk.W)
        ttk.Radiobutton(payment_frame, text="💳 Online Prepaid", 
                       variable=self.payment_var, value="Online Prepaid",
                       command=self.update_payment_method).pack(anchor=tk.W)
        
        # Action buttons
        button_frame = ttk.Frame(right_panel)
        button_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(button_frame, text="✅ SUBMIT ORDER", 
                   command=self.submit_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="❌ Clear Cart", 
                   command=self.clear_cart).pack(side=tk.LEFT, padx=5)
        
        # Token display (initially hidden)
        self.token_frame = ttk.LabelFrame(right_panel, text="🎟️ ORDER TOKEN", padding=10)
        self.token_frame.pack(fill=tk.X, pady=5)
        self.token_label = ttk.Label(self.token_frame, text="Token will appear here", 
                                     font=("Arial", 14, "bold"), foreground="green")
        self.token_label.pack()
        
        self.instructions_label = ttk.Label(right_panel, text="⬅️ Select items from menu to start ordering", 
                                           font=("Arial", 9), foreground="gray")
        self.instructions_label.pack(pady=5)
    
    def filter_menu(self, event):
        """Filter menu by category"""
        category = self.category_var.get()
        self.menu_tree.delete(*self.menu_tree.get_children())
        
        items = self.menu_loader.get_menu_by_category(category)
        for item in items:
            if item['available']:
                self.menu_tree.insert("", tk.END, text=item['name'], 
                                     values=(f"₹{item['price']}", item['description']),
                                     tags=('item',))
    
    def create_new_order(self):
        """Create a new order"""
        student_id = self.student_id_entry.get().strip()
        if not student_id:
            messagebox.showerror("Error", "Please enter Student ID!")
            return
        
        self.current_student = student_id
        self.current_order = self.order_manager.create_order(student_id)
        self.cart_tree.delete(*self.cart_tree.get_children())
        self.instructions_label.config(text=f"✓ New order created for {student_id}")
        messagebox.showinfo("Success", f"New order created!\nOrder ID: {self.current_order.order_id}")
    
    def add_to_cart(self):
        """Add selected item to cart"""
        if not self.current_order:
            messagebox.showerror("Error", "Please create a new order first!")
            return
        
        selection = self.menu_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select an item!")
            return
        
        selected_item = self.menu_tree.item(selection[0])
        item_name = selected_item['text']
        quantity = self.qty_var.get()
        
        # Find item in menu
        item = None
        for cat, items in self.menu_loader.menu.items():
            for it in items:
                if it['name'] == item_name:
                    item = it
                    break
        
        if item:
            self.current_order.add_item(item['id'], item['name'], item['price'], quantity)
            self.cart_tree.insert("", tk.END, text=item_name, 
                                 values=(quantity, f"₹{item['price'] * quantity}"))
            self.update_total()
    
    def remove_from_cart(self):
        """Remove selected item from cart"""
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select an item to remove!")
            return
        
        self.cart_tree.delete(selection)
        self.update_total()
    
    def update_total(self):
        """Update total price"""
        if self.current_order:
            total = self.current_order.calculate_total()
            self.instructions_label.config(text=f"Total: ₹{total}")
    
    def update_payment_method(self):
        """Update selected payment method"""
        self.payment_method = self.payment_var.get()
    
    def clear_cart(self):
        """Clear the cart"""
        self.cart_tree.delete(*self.cart_tree.get_children())
        if self.current_order:
            self.current_order.items = []
            self.current_order.total_price = 0
        self.update_total()
    
    def submit_order(self):
        """Submit the order"""
        if not self.current_order:
            messagebox.showerror("Error", "Please create a new order first!")
            return
        
        if not self.current_order.items:
            messagebox.showerror("Error", "Please add items to cart!")
            return
        
        # Generate token number
        token = self.token_gen.get_next_token()
        
        # Set payment method
        self.current_order.set_payment_method(self.payment_method)
        self.current_order.set_token_number(token)
        
        # Submit order
        if self.order_manager.submit_order(self.current_order.order_id):
            # Display token in UI
            self.token_label.config(text=f"🎟️ {token}\n(Your canteen token number)", 
                                   font=("Arial", 16, "bold"))
            
            # Show success message
            order_details = f"""
✅ ORDER SUBMITTED SUCCESSFULLY!

Order ID: {self.current_order.order_id}
🎟️ Token Number: {token}
Student: {self.current_student}
Payment: {self.payment_method}

Total: ₹{self.current_order.total_price}

Items ordered:
"""
            for item in self.current_order.items:
                order_details += f"\n  • {item['name']} x {item['quantity']} = ₹{item['price'] * item['quantity']}"
            
            order_details += f"\n\n⏳ Status: PENDING\n⏱️ Please wait for your token to be called!"
            
            messagebox.showinfo("Order Submitted", order_details)
            
            # Reset for next order
            self.cart_tree.delete(*self.cart_tree.get_children())
            self.student_id_entry.delete(0, tk.END)
            self.current_order = None
            self.instructions_label.config(text="Enter a new Student ID to place another order")
        else:
            messagebox.showerror("Error", "Failed to submit order. Please try again!")


# Usage in main.py:
# from src.ui.student_dashboard_enhanced import StudentDashboardEnhanced
# dashboard = StudentDashboardEnhanced(root, menu_manager, order_manager, db, menu_loader)
