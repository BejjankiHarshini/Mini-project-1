"""
College Menu Loader
Loads menu items from the college menu configuration file
"""
import sys
import os

# Add parent directories to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from config.menu_config import COLLEGE_MENU, PAYMENT_METHODS, DEFAULT_PAYMENT_METHOD


class MenuLoader:
    """Load and manage college menu from configuration"""
    
    def __init__(self, db):
        self.db = db
        self.menu = COLLEGE_MENU
        self.payment_methods = PAYMENT_METHODS
        self.default_payment = DEFAULT_PAYMENT_METHOD
    
    def load_menu_to_database(self):
        """
        Load all menu items from configuration into the database
        This should be called during initialization
        """
        total_items = 0
        
        print("\n📋 Loading College Menu from Configuration...")
        print("-" * 60)
        
        for category, items in self.menu.items():
            print(f"\n🔖 Category: {category}")
            for item in items:
                try:
                    # Save to database
                    with self.db.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute('''
                            INSERT OR REPLACE INTO menu_items 
                            (item_id, name, description, price, category, available)
                            VALUES (?, ?, ?, ?, ?, ?)
                        ''', (
                            item['id'],
                            item['name'],
                            item['description'],
                            item['price'],
                            category,
                            item['available']
                        ))
                    
                    print(f"   ✓ {item['name']} - ₹{item['price']}")
                    total_items += 1
                
                except Exception as e:
                    print(f"   ✗ Error loading {item['name']}: {e}")
        
        print(f"\n✅ Loaded {total_items} items successfully!")
        return total_items
    
    def get_menu_by_category(self, category):
        """Get all items in a specific category"""
        if category in self.menu:
            return self.menu[category]
        return []
    
    def get_all_categories(self):
        """Get all available categories"""
        return list(self.menu.keys())
    
    def get_all_items_flat(self):
        """Get all items as a flat list"""
        all_items = []
        for category, items in self.menu.items():
            for item in items:
                item_copy = item.copy()
                item_copy['category'] = category
                all_items.append(item_copy)
        return all_items
    
    def get_item_by_id(self, item_id):
        """Get an item by its ID"""
        for category, items in self.menu.items():
            for item in items:
                if item['id'] == item_id:
                    return item
        return None
    
    def get_available_items(self):
        """Get only available items"""
        available = []
        for category, items in self.menu.items():
            for item in items:
                if item['available']:
                    item_copy = item.copy()
                    item_copy['category'] = category
                    available.append(item_copy)
        return available
    
    def get_payment_methods(self):
        """Get all available payment methods"""
        return self.payment_methods
    
    def get_default_payment_method(self):
        """Get default payment method"""
        return self.default_payment
    
    @staticmethod
    def get_menu_summary():
        """Get summary of menu structure"""
        summary = "📊 MENU SUMMARY:\n"
        summary += "-" * 50 + "\n"
        
        total_items = 0
        for category, items in COLLEGE_MENU.items():
            count = len(items)
            summary += f"  {category}: {count} items\n"
            total_items += count
        
        summary += "-" * 50 + "\n"
        summary += f"  TOTAL: {total_items} items\n"
        
        return summary


# Example usage:
# loader = MenuLoader(db)
# loader.load_menu_to_database()  # Load menu on startup
# items = loader.get_menu_by_category("SNACKS")
# all_items = loader.get_all_items_flat()
