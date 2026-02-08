"""
Token Number Generator for Orders
Generates unique DAILY serial token numbers (1 to N) that reset each day
"""
from datetime import datetime
import sqlite3

class TokenGenerator:
    """Generate daily serial token numbers for orders (1 to N per day)"""
    
    def __init__(self, db, prefix="TOK"):
        self.db = db
        self.prefix = prefix
    
    def get_today_count(self):
        """Get how many tokens generated today"""
        today = datetime.now().strftime("%Y-%m-%d")
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                # Use strftime to extract date and compare
                cursor.execute('''
                    SELECT COUNT(*) FROM orders 
                    WHERE strftime("%Y-%m-%d", created_at) = ?
                ''', (today,))
                result = cursor.fetchone()
                count = result[0] if result else 0
                print(f"[DEBUG] Today ({today}): {count} orders found")
                return count
        except Exception as e:
            print(f"[ERROR] Error getting today's count: {e}")
            return 0
    
    def generate_token(self):
        """Generate a unique daily serial token number"""
        # Get today's date
        today = datetime.now()
        date_str = today.strftime("%d%m%y")  # Format: DDMMYY
        
        # Get today's order count and increment
        today_count = self.get_today_count()
        serial_number = today_count + 1  # Next serial number (1-based)
        
        # Format: Serial number only (1, 2, 3... to N) or with prefix
        # Format: TOK-DDMMYY-XXXX (e.g., TOK-070226-0001)
        serial_str = str(serial_number).zfill(4)
        token_number = f"{self.prefix}-{date_str}-{serial_str}"
        
        print(f"[TOKEN] Generated: {token_number} (Serial: {serial_number} for {date_str})")
        
        return token_number, serial_number
    
    def get_next_token(self):
        """Get next token number"""
        token, serial = self.generate_token()
        return token, serial
    
    @staticmethod
    def format_token_display(token_number, serial_number=None):
        """Format token number for display on receipt/screen"""
        if serial_number:
            return f"Your Order is Placed\nYour Token Number is: {token_number}"
        return f"Your Order is Placed\nYour Token Number is: {token_number}"
    
    @staticmethod
    def get_token_from_order(db, order_id):
        """Retrieve token number for an order"""
        try:
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT token_number FROM orders WHERE order_id = ?', (order_id,))
                row = cursor.fetchone()
                if row:
                    return row[0]
        except Exception as e:
            print(f"Error retrieving token: {e}")
        return None


# Quick usage examples:
# token_gen = TokenGenerator(db)
# token, serial = token_gen.get_next_token()  # Returns ("TOK-070226-0001", 1)
# print(TokenGenerator.format_token_display(token, serial))  # Prints "Your Order is Placed\nYour Token Number is: TOK-070226-0001"
