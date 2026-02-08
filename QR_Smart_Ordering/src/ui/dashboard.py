import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class StudentUI:
    """Student Dashboard UI"""
    
    def __init__(self, root, menu_manager, order_manager, db):
        self.root = root
        self.menu_manager = menu_manager
        self.order_manager = order_manager
        self.db = db
        self.current_order = None
        self.current_student = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup student UI"""
        self.root.title("🍔 Smart Ordering System - Student Dashboard")
        self.root.geometry("900x600")
        
        # Header
        header = ttk.Frame(self.root)
        header.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header, text="📱 Student Ordering Portal", font=("Arial", 16, "bold")).pack(side=tk.LEFT)
        
        # Main content
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Menu
        left_panel = ttk.LabelFrame(main_frame, text="Menu Items", padding=10)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Menu tree
        self.menu_tree = ttk.Treeview(left_panel, columns=("Price", "Category"), height=15)
        self.menu_tree.column("#0", width=150)
        self.menu_tree.column("Price", width=80)
        self.menu_tree.column("Category", width=100)
        
        self.menu_tree.heading("#0", text="Item Name")
        self.menu_tree.heading("Price", text="Price (₹)")
        self.menu_tree.heading("Category", text="Category")
        
        scrollbar = ttk.Scrollbar(left_panel, orient=tk.VERTICAL, command=self.menu_tree.yview)
        self.menu_tree.configure(yscrollcommand=scrollbar.set)
        
        self.menu_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Right panel - Order
        right_panel = ttk.LabelFrame(main_frame, text="Current Order", padding=10)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        ttk.Label(right_panel, text="Student ID:").pack(anchor=tk.W)
        self.student_entry = ttk.Entry(right_panel, width=20)
        self.student_entry.pack(anchor=tk.W, pady=5)
        
        ttk.Button(right_panel, text="Start New Order", command=self.create_new_order).pack(pady=5)
        
        # Order items
        ttk.Label(right_panel, text="Order Items:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        self.order_tree = ttk.Treeview(right_panel, columns=("Qty", "Total"), height=10)
        self.order_tree.column("#0", width=100)
        self.order_tree.column("Qty", width=50)
        self.order_tree.column("Total", width=70)
        
        self.order_tree.heading("#0", text="Item")
        self.order_tree.heading("Qty", text="Qty")
        self.order_tree.heading("Total", text="Total (₹)")
        
        self.order_tree.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Order total
        ttk.Label(right_panel, text="Total Price: ₹0.00", font=("Arial", 10, "bold")).pack(anchor=tk.E, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(right_panel)
        button_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(button_frame, text="Add Item", command=self.add_item_to_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Remove Item", command=self.remove_item_from_order).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Submit Order", command=self.submit_order).pack(side=tk.LEFT, padx=5)
        
        self.load_menu_items()
    
    def load_menu_items(self):
        """Load menu items into tree"""
        items = self.menu_manager.get_available_items()
        
        categories = {}
        for item in items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = self.menu_tree.insert("", "end", text=cat)
            
            self.menu_tree.insert(categories[cat], "end", text=item['name'],
                                values=(f"₹{item['price']}", item['category']))
    
    def create_new_order(self):
        """Create new order"""
        student_id = self.student_entry.get()
        if not student_id:
            messagebox.showerror("Error", "Please enter Student ID")
            return
        
        self.current_student = student_id
        self.current_order = self.order_manager.create_order(student_id)
        
        self.order_tree.delete(*self.order_tree.get_children())
        messagebox.showinfo("Success", f"Order {self.current_order.order_id} created")
    
    def add_item_to_order(self):
        """Add selected item to order"""
        if not self.current_order:
            messagebox.showerror("Error", "Create new order first")
            return
        
        selection = self.menu_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Select an item")
            return
        
        item_name = self.menu_tree.item(selection[0], "text")
        item = self.db.get_menu_item(item_name)
        
        if item:
            self.current_order.add_item(item['item_id'], item['name'], item['price'], 1)
            self.order_tree.insert("", "end", text=item['name'], values=(1, f"₹{item['price']}"))
            messagebox.showinfo("Success", f"{item['name']} added to order")
    
    def remove_item_from_order(self):
        """Remove item from order"""
        if not self.current_order:
            return
        
        selection = self.order_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Select an item to remove")
            return
        
        self.order_tree.delete(selection[0])
        messagebox.showinfo("Success", "Item removed from order")
    
    def submit_order(self):
        """Submit order"""
        if not self.current_order or not self.current_order.items:
            messagebox.showerror("Error", "Order is empty")
            return
        
        if self.order_manager.submit_order(self.current_order.order_id):
            messagebox.showinfo("Success", f"Order submitted! Total: ₹{self.current_order.total_price}")
            self.current_order = None
            self.order_tree.delete(*self.order_tree.get_children())
        else:
            messagebox.showerror("Error", "Failed to submit order")


class AdminUI:
    """Admin Dashboard UI"""
    
    def __init__(self, root, menu_manager, order_manager, db):
        self.root = root
        self.menu_manager = menu_manager
        self.order_manager = order_manager
        self.db = db
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup admin UI"""
        self.root.title("⚙️ Smart Ordering System - Admin Dashboard")
        self.root.geometry("1000x650")
        
        # Notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Menu Management Tab
        menu_frame = ttk.Frame(notebook)
        notebook.add(menu_frame, text="📋 Menu Management")
        self.setup_menu_tab(menu_frame)
        
        # Orders Tab
        orders_frame = ttk.Frame(notebook)
        notebook.add(orders_frame, text="📦 Orders")
        self.setup_orders_tab(orders_frame)
        
        # Statistics Tab
        stats_frame = ttk.Frame(notebook)
        notebook.add(stats_frame, text="📊 Statistics")
        self.setup_stats_tab(stats_frame)
    
    def setup_menu_tab(self, frame):
        """Setup menu management tab"""
        control_frame = ttk.LabelFrame(frame, text="Add New Item", padding=10)
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(control_frame, text="Item ID:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        item_id_entry = ttk.Entry(control_frame)
        item_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(control_frame, text="Name:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        name_entry = ttk.Entry(control_frame)
        name_entry.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(control_frame, text="Price:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        price_entry = ttk.Entry(control_frame)
        price_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(control_frame, text="Category:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        category_entry = ttk.Entry(control_frame)
        category_entry.grid(row=1, column=3, padx=5, pady=5)
        
        def add_item():
            try:
                self.menu_manager.add_menu_item(
                    item_id_entry.get(),
                    name_entry.get(),
                    "Description",
                    float(price_entry.get()),
                    category_entry.get()
                )
                messagebox.showinfo("Success", "Item added successfully")
                self.refresh_menu_tree()
            except Exception as e:
                messagebox.showerror("Error", str(e))
        
        ttk.Button(control_frame, text="Add Item", command=add_item).grid(row=2, column=0, columnspan=4, pady=10)
        
        # Menu list
        list_frame = ttk.LabelFrame(frame, text="Menu Items", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.menu_list_tree = ttk.Treeview(list_frame, columns=("Price", "Category", "Status"), height=15)
        self.menu_list_tree.column("#0", width=150)
        self.menu_list_tree.column("Price", width=100)
        self.menu_list_tree.column("Category", width=100)
        self.menu_list_tree.column("Status", width=100)
        
        self.menu_list_tree.heading("#0", text="Item Name")
        self.menu_list_tree.heading("Price", text="Price (₹)")
        self.menu_list_tree.heading("Category", text="Category")
        self.menu_list_tree.heading("Status", text="Status")
        
        self.menu_list_tree.pack(fill=tk.BOTH, expand=True)
        
        self.refresh_menu_tree()
    
    def refresh_menu_tree(self):
        """Refresh menu tree"""
        self.menu_list_tree.delete(*self.menu_list_tree.get_children())
        items = self.menu_manager.get_all_menu_items()
        for item in items:
            status = "Available" if item['available'] else "Unavailable"
            self.menu_list_tree.insert("", "end", text=item['name'],
                                      values=(f"₹{item['price']}", item['category'], status))
    
    def setup_orders_tab(self, frame):
        """Setup orders tab"""
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(button_frame, text="Refresh", command=self.refresh_orders_tree).pack(side=tk.LEFT, padx=5)
        
        list_frame = ttk.LabelFrame(frame, text="All Orders", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.orders_tree = ttk.Treeview(list_frame, columns=("Student", "Status", "Total"), height=15)
        self.orders_tree.column("#0", width=150)
        self.orders_tree.column("Student", width=100)
        self.orders_tree.column("Status", width=100)
        self.orders_tree.column("Total", width=100)
        
        self.orders_tree.heading("#0", text="Order ID")
        self.orders_tree.heading("Student", text="Student ID")
        self.orders_tree.heading("Status", text="Status")
        self.orders_tree.heading("Total", text="Total (₹)")
        
        self.orders_tree.pack(fill=tk.BOTH, expand=True)
        
        self.refresh_orders_tree()
    
    def refresh_orders_tree(self):
        """Refresh orders tree"""
        self.orders_tree.delete(*self.orders_tree.get_children())
        orders = self.order_manager.get_all_orders()
        for order in orders:
            self.orders_tree.insert("", "end", text=order['order_id'],
                                   values=(order['student_id'], order['status'], f"₹{order['total_price']}"))
    
    def setup_stats_tab(self, frame):
        """Setup statistics tab"""
        stats_frame = ttk.LabelFrame(frame, text="System Statistics", padding=20)
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        stats = self.db.get_statistics()
        
        ttk.Label(stats_frame, text=f"📊 Total Menu Items: {stats['menu_items']}", 
                 font=("Arial", 14)).pack(anchor=tk.W, pady=10)
        ttk.Label(stats_frame, text=f"📦 Total Orders: {stats['total_orders']}", 
                 font=("Arial", 14)).pack(anchor=tk.W, pady=10)
        ttk.Label(stats_frame, text=f"👥 Total Students: {stats['total_students']}", 
                 font=("Arial", 14)).pack(anchor=tk.W, pady=10)
        ttk.Label(stats_frame, text=f"💰 Total Revenue: ₹{stats['total_revenue']}", 
                 font=("Arial", 14)).pack(anchor=tk.W, pady=10)
