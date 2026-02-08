from datetime import datetime

class MenuItem:
    """Represents a menu item"""
    
    def __init__(self, item_id, name, description, price, category, available=True):
        self.item_id = item_id
        self.name = name
        self.description = description
        self.price = float(price)
        self.category = category
        self.available = available
        self.created_at = datetime.now()
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'item_id': self.item_id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'category': self.category,
            'available': self.available
        }


class MenuManager:
    """Manage menu items"""
    
    def __init__(self, db):
        self.db = db
        self.menu_items = {}
    
    def add_menu_item(self, item_id, name, description, price, category):
        """Add a new menu item"""
        item = MenuItem(item_id, name, description, price, category)
        success = self.db.save_menu_item(item)
        if success:
            self.menu_items[item_id] = item
            print(f"✓ Menu item added: {name} (₹{price})")
            return item
        return None
    
    def get_menu_item(self, item_id):
        """Get a menu item by ID"""
        if item_id in self.menu_items:
            return self.menu_items[item_id]
        return self.db.get_menu_item(item_id)
    
    def get_all_menu_items(self):
        """Get all menu items"""
        items = self.db.get_all_menu_items()
        return items
    
    def get_items_by_category(self, category):
        """Get menu items by category"""
        return self.db.get_items_by_category(category)
    
    def update_menu_item(self, item_id, **kwargs):
        """Update menu item details"""
        if item_id in self.menu_items:
            item = self.menu_items[item_id]
            for key, value in kwargs.items():
                if hasattr(item, key):
                    setattr(item, key, value)
            
            return self.db.update_menu_item(item)
        return False
    
    def toggle_availability(self, item_id):
        """Toggle item availability"""
        item = self.get_menu_item(item_id)
        if item:
            item.available = not item.available
            return self.db.update_menu_item(item)
        return False
    
    def delete_menu_item(self, item_id):
        """Delete a menu item"""
        if item_id in self.menu_items:
            del self.menu_items[item_id]
        return self.db.delete_menu_item(item_id)
    
    def get_available_items(self):
        """Get only available menu items"""
        all_items = self.get_all_menu_items()
        return [item for item in all_items if item['available']]
    
    def load_menu_to_memory(self):
        """Load all menu items to memory"""
        items = self.db.get_all_menu_items()
        for item in items:
            self.menu_items[item['item_id']] = MenuItem(
                item['item_id'],
                item['name'],
                item['description'],
                item['price'],
                item['category'],
                item['available']
            )
        print(f"✓ {len(self.menu_items)} menu items loaded")
