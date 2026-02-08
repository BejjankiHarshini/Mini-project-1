"""
Menu Updater Script
Adds all canteen menu items to the database
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.database.db_manager import Database

def create_menu_items():
    """Create all menu items with categories"""
    
    menu_items = [
        # VEGETARIAN SECTION
        {"item_id": "VEG001", "name": "VEG NOODLES - SINGLE", "price": 60, "category": "Vegetarian", "description": "Vegetable noodles (Single portion)"},
        {"item_id": "VEG002", "name": "VEG NOODLES - FULL", "price": 110, "category": "Vegetarian", "description": "Vegetable noodles (Full portion)"},
        
        {"item_id": "VEG003", "name": "VEG MANCHURIA NOODLES - SINGLE", "price": 70, "category": "Vegetarian", "description": "Veg Manchuria noodles (Single)"},
        {"item_id": "VEG004", "name": "VEG MANCHURIA NOODLES - FULL", "price": 130, "category": "Vegetarian", "description": "Veg Manchuria noodles (Full)"},
        
        {"item_id": "VEG005", "name": "VEG MANCHURIA RICE - SINGLE", "price": 70, "category": "Vegetarian", "description": "Veg Manchuria rice (Single)"},
        {"item_id": "VEG006", "name": "VEG MANCHURIA RICE - FULL", "price": 130, "category": "Vegetarian", "description": "Veg Manchuria rice (Full)"},
        
        {"item_id": "VEG007", "name": "VEG RICE - SINGLE", "price": 60, "category": "Vegetarian", "description": "Vegetable rice (Single)"},
        {"item_id": "VEG008", "name": "VEG RICE - FULL", "price": 110, "category": "Vegetarian", "description": "Vegetable rice (Full)"},
        
        {"item_id": "VEG009", "name": "VEG SCHEZWAN RICE - SINGLE", "price": 90, "category": "Vegetarian", "description": "Veg Schezwan rice (Single)"},
        {"item_id": "VEG010", "name": "VEG SCHEZWAN RICE - FULL", "price": 170, "category": "Vegetarian", "description": "Veg Schezwan rice (Full)"},
        
        {"item_id": "VEG011", "name": "VEG MANCHURIA - SINGLE", "price": 70, "category": "Vegetarian", "description": "Veg Manchuria (Single)"},
        {"item_id": "VEG012", "name": "VEG MANCHURIA - FULL", "price": 130, "category": "Vegetarian", "description": "Veg Manchuria (Full)"},
        
        {"item_id": "VEG013", "name": "LEMON RICE - SINGLE", "price": 70, "category": "Vegetarian", "description": "Lemon rice (Single)"},
        {"item_id": "VEG014", "name": "LEMON RICE - FULL", "price": 130, "category": "Vegetarian", "description": "Lemon rice (Full)"},
        
        {"item_id": "VEG015", "name": "JEERA RICE - SINGLE", "price": 70, "category": "Vegetarian", "description": "Jeera rice (Single)"},
        {"item_id": "VEG016", "name": "JEERA RICE - FULL", "price": 130, "category": "Vegetarian", "description": "Jeera rice (Full)"},
        
        {"item_id": "VEG017", "name": "PUDINA RICE - SINGLE", "price": 70, "category": "Vegetarian", "description": "Pudina rice (Single)"},
        {"item_id": "VEG018", "name": "PUDINA RICE - FULL", "price": 120, "category": "Vegetarian", "description": "Pudina rice (Full)"},
        
        {"item_id": "VEG019", "name": "PULIHORA RICE - SINGLE", "price": 70, "category": "Vegetarian", "description": "Pulihora rice (Single)"},
        {"item_id": "VEG020", "name": "PULIHORA RICE - FULL", "price": 130, "category": "Vegetarian", "description": "Pulihora rice (Full)"},
        
        {"item_id": "VEG021", "name": "CHAPATHI (2 PC) VEG CURRY", "price": 50, "category": "Vegetarian", "description": "2 Chapathi with veg curry"},
        
        {"item_id": "VEG022", "name": "PAROTA (2 PC) VEG CURRY", "price": 60, "category": "Vegetarian", "description": "2 Parota with veg curry"},
        
        # EGG ITEMS SECTION
        {"item_id": "EGG001", "name": "EGG RICE - SINGLE", "price": 70, "category": "Egg Items", "description": "Egg rice (Single)"},
        {"item_id": "EGG002", "name": "EGG RICE - FULL", "price": 130, "category": "Egg Items", "description": "Egg rice (Full)"},
        
        {"item_id": "EGG003", "name": "EGG SCHEZWAN RICE - SINGLE", "price": 100, "category": "Egg Items", "description": "Egg Schezwan rice (Single)"},
        {"item_id": "EGG004", "name": "EGG SCHEZWAN RICE - FULL", "price": 180, "category": "Egg Items", "description": "Egg Schezwan rice (Full)"},
        
        {"item_id": "EGG005", "name": "EGG MANCHURIA RICE - SINGLE", "price": 80, "category": "Egg Items", "description": "Egg Manchuria rice (Single)"},
        {"item_id": "EGG006", "name": "EGG MANCHURIA RICE - FULL", "price": 150, "category": "Egg Items", "description": "Egg Manchuria rice (Full)"},
        
        {"item_id": "EGG007", "name": "EGG NOODLES - SINGLE", "price": 70, "category": "Egg Items", "description": "Egg noodles (Single)"},
        {"item_id": "EGG008", "name": "EGG NOODLES - FULL", "price": 110, "category": "Egg Items", "description": "Egg noodles (Full)"},
        
        {"item_id": "EGG009", "name": "EGG SCHEZWAN NOODLES - SINGLE", "price": 100, "category": "Egg Items", "description": "Egg Schezwan noodles (Single)"},
        {"item_id": "EGG010", "name": "EGG SCHEZWAN NOODLES - FULL", "price": 190, "category": "Egg Items", "description": "Egg Schezwan noodles (Full)"},
        
        {"item_id": "EGG011", "name": "EGG BURJI CHAPATHI - SINGLE", "price": 130, "category": "Egg Items", "description": "Egg burji chapathi (Single)"},
        {"item_id": "EGG012", "name": "EGG BURJI CHAPATHI - FULL", "price": 190, "category": "Egg Items", "description": "Egg burji chapathi (Full)"},
        
        {"item_id": "EGG013", "name": "BREAD OMLET", "price": 70, "category": "Egg Items", "description": "Bread omlet"},
        
        {"item_id": "EGG014", "name": "DOUBLE EGG OMLET", "price": 50, "category": "Egg Items", "description": "Double egg omlet"},
        
        # CHICKEN ITEMS SECTION
        {"item_id": "CHK001", "name": "CHICKEN RICE - SINGLE", "price": 70, "category": "Chicken Items", "description": "Chicken rice (Single)"},
        {"item_id": "CHK002", "name": "CHICKEN RICE - FULL", "price": 130, "category": "Chicken Items", "description": "Chicken rice (Full)"},
        
        {"item_id": "CHK003", "name": "CHICKEN SCHEZWAN RICE - SINGLE", "price": 70, "category": "Chicken Items", "description": "Chicken Schezwan rice (Single)"},
        {"item_id": "CHK004", "name": "CHICKEN SCHEZWAN RICE - FULL", "price": 130, "category": "Chicken Items", "description": "Chicken Schezwan rice (Full)"},
        
        {"item_id": "CHK005", "name": "CHICKEN NOODLES - SINGLE", "price": 70, "category": "Chicken Items", "description": "Chicken noodles (Single)"},
        {"item_id": "CHK006", "name": "CHICKEN NOODLES - FULL", "price": 130, "category": "Chicken Items", "description": "Chicken noodles (Full)"},
        
        {"item_id": "CHK007", "name": "CHICKEN MANCHURIA - SINGLE", "price": 120, "category": "Chicken Items", "description": "Chicken Manchuria (Single)"},
        {"item_id": "CHK008", "name": "CHICKEN MANCHURIA - FULL", "price": 210, "category": "Chicken Items", "description": "Chicken Manchuria (Full)"},
        
        {"item_id": "CHK009", "name": "CHICKEN 65 - SINGLE", "price": 140, "category": "Chicken Items", "description": "Chicken 65 (Single)"},
        {"item_id": "CHK010", "name": "CHICKEN 65 - FULL", "price": 220, "category": "Chicken Items", "description": "Chicken 65 (Full)"},
        
        {"item_id": "CHK011", "name": "CHICKEN CHILLI - SINGLE", "price": 140, "category": "Chicken Items", "description": "Chicken chilli (Single)"},
        {"item_id": "CHK012", "name": "CHICKEN CHILLI - FULL", "price": 220, "category": "Chicken Items", "description": "Chicken chilli (Full)"},
        
        {"item_id": "CHK013", "name": "CHICKEN PAKKODI", "price": 150, "category": "Chicken Items", "description": "Chicken pakkodi"},
        
        {"item_id": "CHK014", "name": "CHICKEN CURRY CHAPATHI", "price": 180, "category": "Chicken Items", "description": "Chicken curry chapathi"},
        
        {"item_id": "CHK015", "name": "CHICKEN CURRY PAROTA", "price": 200, "category": "Chicken Items", "description": "Chicken curry parota"},
        
        {"item_id": "CHK016", "name": "CHICKEN SOUP AND CHAPATI", "price": 90, "category": "Chicken Items", "description": "Chicken soup and chapati"},
    ]
    
    return menu_items


def update_menu():
    """Update database with new menu items"""
    print("\n" + "="*60)
    print("MENU UPDATE SCRIPT")
    print("="*60)
    
    try:
        # Initialize database
        db = Database()
        db.initialize_database()
        
        print("\n[INFO] Clearing existing menu items...")
        
        # Get all existing items
        existing = db.get_all_menu_items()
        print(f"[INFO] Found {len(existing)} existing items")
        
        # Create menu items
        menu_items = create_menu_items()
        
        print(f"\n[INFO] Adding {len(menu_items)} new menu items...")
        print("="*60)
        
        added_count = 0
        failed_count = 0
        
        for item_data in menu_items:
            try:
                # Create item object
                class MenuItem:
                    pass
                
                item = MenuItem()
                item.item_id = item_data['item_id']
                item.name = item_data['name']
                item.description = item_data.get('description', '')
                item.price = item_data['price']
                item.category = item_data['category']
                item.available = True
                
                # Save to database
                if db.save_menu_item(item):
                    added_count += 1
                    print(f"[{item_data['category']:15}] {item_data['name']:40} - RS {item_data['price']:3}")
                else:
                    # Might already exist, try to update
                    failed_count += 1
                    
            except Exception as e:
                print(f"[ERROR] Failed to add {item_data['name']}: {e}")
                failed_count += 1
        
        print("\n" + "="*60)
        print("MENU UPDATE SUMMARY")
        print("="*60)
        print(f"[SUCCESS] Added: {added_count} items")
        print(f"[WARNING] Failed/Skipped: {failed_count} items")
        print(f"[INFO] Total items in menu: {len(menu_items)}")
        
        # Display categories summary
        print("\n[CATEGORIES SUMMARY]")
        all_items = db.get_all_menu_items()
        categories = {}
        for item in all_items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = 0
            categories[cat] += 1
        
        for cat, count in sorted(categories.items()):
            print(f"  - {cat}: {count} items")
        
        print("\n" + "="*60)
        print("[SUCCESS] Menu updated successfully!")
        print("="*60 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Failed to update menu: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    update_menu()
