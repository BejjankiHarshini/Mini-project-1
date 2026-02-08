import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sys
import os
from datetime import datetime
from threading import Thread
from PIL import Image, ImageTk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Add parent path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

try:
    from order_system.token_generator import TokenGenerator
    from qr_module import QRCodeScanner
except ImportError:
    TokenGenerator = None
    QRCodeScanner = None

class StudentDashboardComplete:
    """Complete Student Dashboard with QR scanning, menu, cart, and token generation"""
    
    def __init__(self, root, menu_manager, order_manager, db):
        self.root = root
        self.menu_manager = menu_manager
        self.order_manager = order_manager
        self.db = db
        self.current_order = None
        self.current_student = None
        self.cart_items = {}  # {item_id: {'name': '', 'price': 0, 'qty': 0}}
        self.order_total = 0
        self.payment_method = "Cash on Delivery"
        self.token_generator = TokenGenerator(db) if TokenGenerator else None
        self.current_tab = "welcome"
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup main student dashboard with notebook tabs"""
        self.root.title("🍔 Smart Ordering System - Student Dashboard")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f0f0f0")
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 1: Welcome & QR Scanner
        self.welcome_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.welcome_frame, text="📱 Scan QR Code")
        self.setup_welcome_tab()
        
        # Tab 2: Menu & Cart
        self.menu_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.menu_frame, text="🍽️ Menu & Cart")
        self.setup_menu_tab()
        
        # Tab 3: Order Summary
        self.summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.summary_frame, text="📦 Order Summary")
        self.setup_summary_tab()
        
        # Bind tab change event
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)
    
    def setup_welcome_tab(self):
        """Setup welcome tab with QR scanner"""
        main_frame = ttk.Frame(self.welcome_frame, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = ttk.Label(main_frame, text="🎯 Smart Ordering System", 
                         font=("Arial", 20, "bold"))
        title.pack(pady=20)
        
        # Subtitle
        subtitle = ttk.Label(main_frame, 
                            text="Scan your Canteen Menu QR Code to start ordering",
                            font=("Arial", 12))
        subtitle.pack(pady=10)
        
        # Instructions frame
        instruction_frame = ttk.LabelFrame(main_frame, text="📝 Instructions", padding=15)
        instruction_frame.pack(fill=tk.X, pady=20)
        
        instructions = """
1. Click "Start QR Scanner" button below
2. Show the QR code from your canteen menu
3. The system will automatically detect it
4. Menu will load with all available items
5. Select items and add to cart
6. Proceed to checkout with token generation
        """
        
        instr_label = ttk.Label(instruction_frame, text=instructions, 
                               justify=tk.LEFT, font=("Arial", 10))
        instr_label.pack()
        
        # QR Scanner frame
        qr_frame = ttk.LabelFrame(main_frame, text="🔲 QR Code Scanner", padding=20)
        qr_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Student ID input
        student_input_frame = ttk.Frame(qr_frame)
        student_input_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(student_input_frame, text="Student ID:", 
                 font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5)
        self.student_id_entry = ttk.Entry(student_input_frame, font=("Arial", 11), width=30)
        self.student_id_entry.pack(side=tk.LEFT, padx=5)
        
        # QR Scanner button
        button_frame = ttk.Frame(qr_frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        scan_btn = ttk.Button(button_frame, text="📷 Start QR Scanner", 
                             command=self.start_qr_scanner)
        scan_btn.pack(side=tk.LEFT, padx=10, ipadx=10, ipady=8)
        
        skip_btn = ttk.Button(button_frame, text="⏭️ Skip & Browse Menu", 
                             command=self.skip_to_menu)
        skip_btn.pack(side=tk.LEFT, padx=10, ipadx=10, ipady=8)
        
        show_qr_btn = ttk.Button(button_frame, text="🔲 Show QR Codes", 
                                command=self.show_qr_codes)
        show_qr_btn.pack(side=tk.LEFT, padx=10, ipadx=10, ipady=8)
        
        # Status display
        self.status_label = ttk.Label(qr_frame, text="Ready to scan...", 
                                     font=("Arial", 10), foreground="blue")
        self.status_label.pack(pady=20)
    
    def setup_menu_tab(self):
        """Setup menu and cart tab"""
        main_frame = ttk.Frame(self.menu_frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left side - Menu
        left_frame = ttk.LabelFrame(main_frame, text="🍽️ Menu Items", padding=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Search box
        search_frame = ttk.Frame(left_frame)
        search_frame.pack(fill=tk.X, pady=5)
        ttk.Label(search_frame, text="Filter:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.filter_menu)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Menu tree
        tree_frame = ttk.Frame(left_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        self.menu_tree = ttk.Treeview(tree_frame, columns=("Price", "Category"), height=20)
        self.menu_tree.column("#0", width=180)
        self.menu_tree.column("Price", width=80)
        self.menu_tree.column("Category", width=100)
        
        self.menu_tree.heading("#0", text="Item Name")
        self.menu_tree.heading("Price", text="Price (₹)")
        self.menu_tree.heading("Category", text="Category")
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.menu_tree.yview)
        self.menu_tree.configure(yscrollcommand=scrollbar.set)
        
        self.menu_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add to cart button
        ttk.Button(left_frame, text="➕ Add to Cart", 
                  command=self.add_to_cart).pack(fill=tk.X, pady=5)
        
        # Right side - Cart
        right_frame = ttk.LabelFrame(main_frame, text="🛒 Your Cart", padding=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        # Cart tree
        cart_tree_frame = ttk.Frame(right_frame)
        cart_tree_frame.pack(fill=tk.BOTH, expand=True)
        
        self.cart_tree = ttk.Treeview(cart_tree_frame, columns=("Qty", "Price", "Total"), height=20)
        self.cart_tree.column("#0", width=100)
        self.cart_tree.column("Qty", width=50)
        self.cart_tree.column("Price", width=60)
        self.cart_tree.column("Total", width=80)
        
        self.cart_tree.heading("#0", text="Item")
        self.cart_tree.heading("Qty", text="Qty")
        self.cart_tree.heading("Price", text="Price")
        self.cart_tree.heading("Total", text="Total (₹)")
        
        cart_scrollbar = ttk.Scrollbar(cart_tree_frame, orient=tk.VERTICAL, 
                                       command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=cart_scrollbar.set)
        
        self.cart_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        cart_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Cart total
        total_frame = ttk.Frame(right_frame)
        total_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(total_frame, text="Total:", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        self.cart_total_label = ttk.Label(total_frame, text="₹0.00", 
                                         font=("Arial", 12, "bold"), foreground="green")
        self.cart_total_label.pack(side=tk.LEFT, padx=10)
        
        # Cart buttons
        cart_btn_frame = ttk.Frame(right_frame)
        cart_btn_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(cart_btn_frame, text="➖ Remove Item", 
                  command=self.remove_from_cart).pack(side=tk.LEFT, padx=2, fill=tk.X, expand=True)
        ttk.Button(cart_btn_frame, text="🗑️ Clear Cart", 
                  command=self.clear_cart).pack(side=tk.LEFT, padx=2, fill=tk.X, expand=True)
        ttk.Button(cart_btn_frame, text="✅ Checkout", 
                  command=self.proceed_to_checkout).pack(side=tk.LEFT, padx=2, fill=tk.X, expand=True)
        
        self.load_menu_items()
    
    def setup_summary_tab(self):
        """Setup order summary and receipt tab"""
        main_frame = ttk.Frame(self.summary_frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title = ttk.Label(main_frame, text="📋 Order Summary & Receipt", 
                         font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Summary text area
        self.summary_text = scrolledtext.ScrolledText(main_frame, height=25, width=80, 
                                                      font=("Courier", 10))
        self.summary_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, text="🖨️ Print Receipt", 
                  command=self.print_receipt).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="📋 Copy to Clipboard", 
                  command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 New Order", 
                  command=self.start_new_order).pack(side=tk.LEFT, padx=5)
    
    def on_tab_changed(self, event=None):
        """Handle tab change"""
        current_tab = self.notebook.index(self.notebook.select())
        if current_tab == 1:  # Menu tab
            self.load_menu_items()
        elif current_tab == 2:  # Summary tab
            self.display_order_summary()
    
    def start_qr_scanner(self):
        """Start QR code scanner"""
        student_id = self.student_id_entry.get().strip()
        if not student_id:
            messagebox.showerror("Error", "Please enter Student ID")
            return
        
        if not QRCodeScanner:
            messagebox.showerror("Error", "QR Scanner not available. Please install required packages:\npip install opencv-python pyzbar")
            return
        
        self.current_student = student_id
        self.status_label.config(text="🔴 Scanning... Please show QR code", foreground="red")
        self.root.update()
        
        # Run scanner in thread
        scanner_thread = Thread(target=self._run_scanner, daemon=True)
        scanner_thread.start()
    
    def _run_scanner(self):
        """Internal scanner thread"""
        try:
            scanner = QRCodeScanner()
            scanner.start_scanning(callback=self.on_qr_detected)
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}", foreground="red")
    
    def on_qr_detected(self, qr_data):
        """Callback when QR code is detected"""
        print(f"✓ QR Code detected: {qr_data}")
        self.status_label.config(text=f"✅ QR Detected! Loading menu...", foreground="green")
        
        # Switch to menu tab
        self.root.after(500, lambda: self.notebook.select(1))
        self.status_label.config(text="✅ Menu loaded! Select items", foreground="green")
    
    def skip_to_menu(self):
        """Skip QR scanning and go to menu"""
        student_id = self.student_id_entry.get().strip()
        if not student_id:
            messagebox.showerror("Error", "Please enter Student ID")
            return
        
        self.current_student = student_id
        self.notebook.select(1)
    
    def show_qr_codes(self):
        """Show available QR codes from data/qr_codes folder"""
        try:
            qr_folder = "data/qr_codes"
            if not os.path.exists(qr_folder):
                messagebox.showerror("Error", f"QR codes folder not found: {qr_folder}")
                return
            
            # Get all QR code files
            qr_files = [f for f in os.listdir(qr_folder) if f.endswith(('.png', '.jpg', '.jpeg'))]
            
            if not qr_files:
                messagebox.showerror("Error", "No QR codes found in data/qr_codes folder")
                return
            
            # Create new window to display QR codes
            qr_window = tk.Toplevel(self.root)
            qr_window.title("🔲 Available QR Codes")
            qr_window.geometry("900x700")
            
            # Create notebook for QR codes
            qr_notebook = ttk.Notebook(qr_window)
            qr_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Add each QR code as a tab
            for idx, qr_file in enumerate(sorted(qr_files)):
                qr_path = os.path.join(qr_folder, qr_file)
                
                try:
                    # Load image
                    img = Image.open(qr_path)
                    
                    # Create frame for this QR code
                    frame = ttk.Frame(qr_notebook)
                    qr_notebook.add(frame, text=qr_file)
                    
                    # Convert image to PhotoImage
                    photo = ImageTk.PhotoImage(img)
                    
                    # Display image
                    label = tk.Label(frame, image=photo)
                    label.image = photo  # Keep a reference
                    label.pack(pady=20, padx=20, expand=True)
                    
                    # Add file name below
                    info_label = tk.Label(frame, text=f"File: {qr_file}", font=("Arial", 10))
                    info_label.pack(pady=5)
                    
                    # Add instruction
                    instr = tk.Label(frame, 
                                    text="🔲 Show this QR code to the scanner to continue ordering", 
                                    font=("Arial", 9), foreground="blue")
                    instr.pack(pady=5)
                    
                except Exception as e:
                    print(f"Error loading QR code {qr_file}: {e}")
                    continue
            
            messagebox.showinfo("QR Codes Displayed", 
                              f"Showing {len(qr_files)} QR codes.\nScroll through tabs to see all QR codes.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load QR codes: {str(e)}")
    
    def _run_scanner(self):
        """Internal scanner thread"""
        try:
            scanner = QRCodeScanner()
            scanner.start_scanning(callback=self.on_qr_detected)
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}", foreground="red")
    
    def on_qr_detected(self, qr_data):
        """Callback when QR code is detected"""
        print(f"✓ QR Code detected: {qr_data}")
        self.status_label.config(text=f"✅ QR Detected! Loading menu...", foreground="green")
        
        # Switch to menu tab
        self.root.after(500, lambda: self.notebook.select(1))
    
    def load_menu_items(self):
        """Load menu items into tree"""
        # Clear existing items
        for item in self.menu_tree.get_children():
            self.menu_tree.delete(item)
        
        items = self.menu_manager.get_available_items()
        categories = {}
        
        for item in items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = self.menu_tree.insert("", "end", text=cat, tags=("category",))
            
            self.menu_tree.insert(categories[cat], "end", 
                                 text=item['name'],
                                 values=(f"₹{item['price']}", item['category']),
                                 tags=(item['item_id'],))
    
    def filter_menu(self, *args):
        """Filter menu items based on search"""
        search_term = self.search_var.get().lower()
        
        # Reload menu
        self.load_menu_items()
        
        if not search_term:
            return
        
        # Hide items that don't match
        for item in self.menu_tree.get_children():
            for subitem in self.menu_tree.get_children(item):
                if search_term not in self.menu_tree.item(subitem, "text").lower():
                    self.menu_tree.delete(subitem)
    
    def add_to_cart(self):
        """Add selected item to cart"""
        if not self.current_student:
            messagebox.showerror("Error", "Please enter Student ID first")
            return
        
        selection = self.menu_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select an item")
            return
        
        item_id = self.menu_tree.item(selection[0], "tags")[0]
        item_name = self.menu_tree.item(selection[0], "text")
        item_data = self.db.get_menu_item(item_name)
        
        if not item_data:
            messagebox.showerror("Error", "Item not found")
            return
        
        # Add to cart
        if item_id not in self.cart_items:
            self.cart_items[item_id] = {
                'name': item_name,
                'price': item_data['price'],
                'qty': 1
            }
        else:
            self.cart_items[item_id]['qty'] += 1
        
        self.update_cart_display()
        messagebox.showinfo("Success", f"✅ {item_name} added to cart")
    
    def remove_from_cart(self):
        """Remove selected item from cart"""
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showerror("Error", "Please select an item to remove")
            return
        
        item_name = self.cart_tree.item(selection[0], "text")
        
        # Find and remove
        for item_id, item_data in list(self.cart_items.items()):
            if item_data['name'] == item_name:
                del self.cart_items[item_id]
                break
        
        self.update_cart_display()
        messagebox.showinfo("Success", "✅ Item removed from cart")
    
    def clear_cart(self):
        """Clear all items from cart"""
        if not self.cart_items:
            messagebox.showinfo("Info", "Cart is already empty")
            return
        
        if messagebox.askyesno("Confirm", "Clear all items from cart?"):
            self.cart_items = {}
            self.update_cart_display()
    
    def update_cart_display(self):
        """Update cart tree display and total"""
        # Clear cart tree
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)
        
        # Calculate total
        self.order_total = 0
        for item_id, item_data in self.cart_items.items():
            qty = item_data['qty']
            price = item_data['price']
            total = qty * price
            self.order_total += total
            
            self.cart_tree.insert("", "end", text=item_data['name'],
                                 values=(qty, f"₹{price}", f"₹{total}"))
        
        # Update total label
        self.cart_total_label.config(text=f"₹{self.order_total:.2f}")
    
    def proceed_to_checkout(self):
        """Proceed to checkout"""
        if not self.cart_items:
            messagebox.showerror("Error", "Cart is empty")
            return
        
        if not self.current_student:
            messagebox.showerror("Error", "Student ID not set")
            return
        
        # Show payment selection dialog
        self.show_payment_dialog()
    
    def show_payment_dialog(self):
        """Show payment selection dialog"""
        payment_window = tk.Toplevel(self.root)
        payment_window.title("💳 Select Payment Method")
        payment_window.geometry("400x250")
        payment_window.resizable(False, False)
        
        # Title
        title = ttk.Label(payment_window, text="Select Payment Method", 
                         font=("Arial", 14, "bold"))
        title.pack(pady=20)
        
        # Payment options
        self.payment_var = tk.StringVar(value="Cash on Delivery")
        
        payment_options = [
            ("💵 Cash on Delivery", "Cash on Delivery"),
            ("💳 Card Payment", "Card"),
            ("🏦 Bank Transfer", "Bank Transfer"),
            ("📱 UPI", "UPI")
        ]
        
        for text, value in payment_options:
            ttk.Radiobutton(payment_window, text=text, variable=self.payment_var,
                           value=value).pack(anchor=tk.W, padx=50, pady=5)
        
        # Buttons
        btn_frame = ttk.Frame(payment_window)
        btn_frame.pack(fill=tk.X, padx=20, pady=20)
        
        ttk.Button(btn_frame, text="✅ Confirm Payment", 
                  command=lambda: self.submit_order(payment_window)).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        ttk.Button(btn_frame, text="❌ Cancel", 
                  command=payment_window.destroy).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
    
    def submit_order(self, payment_window):
        """Submit order with payment and token"""
        payment_method = self.payment_var.get()
        payment_window.destroy()
        
        try:
            # Create order
            self.current_order = self.order_manager.create_order(self.current_student)
            
            # Add items to order
            for item_id, item_data in self.cart_items.items():
                self.current_order.add_item(item_id, item_data['name'], 
                                           item_data['price'], item_data['qty'])
            
            # Generate token
            token_number = self.token_generator.get_next_token() if self.token_generator else "TOK-ERROR"
            
            # Update order with payment and token
            self.current_order.payment_method = payment_method
            self.current_order.token_number = token_number
            self.current_order.payment_status = "Pending"
            
            # Save order to database
            if self.order_manager.submit_order(self.current_order.order_id):
                # Update order with token and payment
                self.db.update_order_payment(self.current_order.order_id, 
                                            payment_method, token_number, "Pending")
                
                # Show success message
                messagebox.showinfo("✅ Order Confirmed!", 
                                  f"Order ID: {self.current_order.order_id}\n"
                                  f"Token: {token_number}\n"
                                  f"Amount: ₹{self.order_total:.2f}\n"
                                  f"Payment: {payment_method}")
                
                # Go to summary tab
                self.notebook.select(2)
                
                # Clear cart
                self.cart_items = {}
                self.update_cart_display()
            else:
                messagebox.showerror("Error", "Failed to submit order")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error submitting order: {str(e)}")
            print(f"Order submission error: {e}")
    
    def display_order_summary(self):
        """Display order summary and receipt"""
        if not self.current_order:
            summary_text = """
╔═══════════════════════════════════════════════╗
║     SMART ORDERING SYSTEM - RECEIPT          ║
╚═══════════════════════════════════════════════╝

No order placed yet.

Please:
1. Select items from the menu
2. Add them to cart
3. Click "Checkout"
4. Your receipt will appear here

═══════════════════════════════════════════════
            """
            self.summary_text.delete(1.0, tk.END)
            self.summary_text.insert(1.0, summary_text)
            return
        
        # Generate receipt
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        receipt = f"""
╔═══════════════════════════════════════════════╗
║     SMART ORDERING SYSTEM - RECEIPT          ║
╚═══════════════════════════════════════════════╝

Order ID:           {self.current_order.order_id}
Student ID:         {self.current_student}
Date & Time:        {timestamp}

───────────────────────────────────────────────
Items Ordered:
───────────────────────────────────────────────
"""
        
        # Add items
        for item in self.current_order.items:
            item_total = item['price'] * item['quantity']
            receipt += f"{item['name']:30} x{item['quantity']:3} ₹{item_total:8.2f}\n"
        
        receipt += f"""
───────────────────────────────────────────────
Subtotal:                       ₹{self.order_total:8.2f}
Taxes (if any):                 ₹{0:8.2f}
───────────────────────────────────────────────
TOTAL AMOUNT:                   ₹{self.order_total:8.2f}

───────────────────────────────────────────────
🎟️  TOKEN NUMBER: {self.current_order.token_number}
───────────────────────────────────────────────

Payment Method:     {self.current_order.payment_method}
Status:             {self.current_order.payment_status}

───────────────────────────────────────────────
Thank you for your order!
Please keep this receipt for reference.
═══════════════════════════════════════════════
        """
        
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(1.0, receipt)
    
    def print_receipt(self):
        """Print receipt"""
        if not self.current_order:
            messagebox.showwarning("Warning", "No order to print")
            return
        
        receipt_text = self.summary_text.get(1.0, tk.END)
        print("\n\n" + receipt_text + "\n\n")
        messagebox.showinfo("Success", "Receipt printed to console")
    
    def copy_to_clipboard(self):
        """Copy receipt to clipboard"""
        try:
            receipt_text = self.summary_text.get(1.0, tk.END)
            self.root.clipboard_clear()
            self.root.clipboard_append(receipt_text)
            self.root.update()
            messagebox.showinfo("Success", "Receipt copied to clipboard")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")
    
    def start_new_order(self):
        """Start new order"""
        if messagebox.askyesno("Confirm", "Start a new order?"):
            self.current_order = None
            self.cart_items = {}
            self.order_total = 0
            self.student_id_entry.delete(0, tk.END)
            self.update_cart_display()
            self.notebook.select(0)


# Alias for backward compatibility
StudentUI = StudentDashboardComplete
