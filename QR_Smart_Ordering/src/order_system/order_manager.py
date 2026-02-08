from datetime import datetime
import json

class Order:
    """Represents a single order"""
    
    def __init__(self, order_id, student_id, items=None, status="pending", token_number=None, payment_method="Cash on Delivery"):
        self.order_id = order_id
        self.student_id = student_id
        self.token_number = token_number
        self.items = items or []  # List of {item_id, name, price, quantity}
        self.status = status  # pending, confirmed, preparing, ready, delivered
        self.payment_method = payment_method  # Cash on Delivery, Prepaid
        self.payment_status = "pending"  # pending, completed, failed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
        self.total_price = 0.0
    
    def add_item(self, item_id, item_name, price, quantity=1):
        """Add item to order"""
        self.items.append({
            'item_id': item_id,
            'name': item_name,
            'price': float(price),
            'quantity': quantity
        })
        self.calculate_total()
    
    def remove_item(self, item_id):
        """Remove item from order"""
        self.items = [item for item in self.items if item['item_id'] != item_id]
        self.calculate_total()
    
    def calculate_total(self):
        """Calculate total order price"""
        self.total_price = sum(item['price'] * item['quantity'] for item in self.items)
        return self.total_price
    
    def update_status(self, new_status):
        """Update order status"""
        valid_statuses = ["pending", "confirmed", "preparing", "ready", "delivered", "cancelled"]
        if new_status in valid_statuses:
            self.status = new_status
            self.updated_at = datetime.now()
            return True
        return False
    
    def to_dict(self):
        """Convert order to dictionary"""
        return {
            'order_id': self.order_id,
            'student_id': self.student_id,
            'token_number': self.token_number,
            'items': self.items,
            'status': self.status,
            'payment_method': self.payment_method,
            'payment_status': self.payment_status,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'total_price': self.total_price
        }
    
    def set_payment_method(self, payment_method):
        """Set payment method for order"""
        self.payment_method = payment_method
    
    def set_token_number(self, token_number):
        """Set token number for order"""
        self.token_number = token_number


class OrderManager:
    """Manage orders and order operations"""
    
    def __init__(self, db):
        self.db = db
        self.active_orders = {}
    
    def create_order(self, student_id):
        """Create a new order"""
        order_id = self.db.generate_order_id()
        order = Order(order_id, student_id)
        self.active_orders[order_id] = order
        print(f"✓ Order created: {order_id}")
        return order
    
    def add_item_to_order(self, order_id, item_id, item_name, price, quantity=1):
        """Add item to an existing order"""
        if order_id in self.active_orders:
            self.active_orders[order_id].add_item(item_id, item_name, price, quantity)
            print(f"✓ Item added to order {order_id}")
            return True
        return False
    
    def submit_order(self, order_id):
        """Submit an order to database"""
        if order_id in self.active_orders:
            order = self.active_orders[order_id]
            if not order.items:
                print("✗ Cannot submit empty order")
                return False
            
            success = self.db.save_order(order)
            if success:
                print(f"✓ Order {order_id} submitted successfully")
                del self.active_orders[order_id]
            return success
        return False
    
    def get_order_status(self, order_id):
        """Get status of an order"""
        return self.db.get_order_status(order_id)
    
    def update_order_status(self, order_id, new_status):
        """Update order status"""
        return self.db.update_order_status(order_id, new_status)
    
    def get_student_orders(self, student_id):
        """Get all orders for a student"""
        return self.db.get_student_orders(student_id)
    
    def get_all_orders(self):
        """Get all orders (admin only)"""
        return self.db.get_all_orders()
    
    def cancel_order(self, order_id):
        """Cancel an order"""
        if order_id in self.active_orders:
            del self.active_orders[order_id]
            return True
        
        return self.db.update_order_status(order_id, "cancelled")
    
    def get_active_order(self, order_id):
        """Get active order from memory"""
        return self.active_orders.get(order_id)
