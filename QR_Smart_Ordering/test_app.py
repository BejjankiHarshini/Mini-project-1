"""
Test file to verify all components work correctly
"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from database import Database
from order_system import Order, OrderManager, MenuItem, MenuManager
from qr_module import QRCodeScanner

class TestDatabase(unittest.TestCase):
    """Test database operations"""
    
    def setUp(self):
        self.db = Database("data/test_ordering_system.db")
        self.db.initialize_database()
    
    def test_save_menu_item(self):
        """Test saving menu item"""
        item = MenuItem("TEST001", "Test Item", "Test Description", 50, "Test")
        result = self.db.save_menu_item(item)
        self.assertTrue(result)
    
    def test_get_menu_item(self):
        """Test retrieving menu item"""
        item = MenuItem("TEST001", "Test Item", "Test Description", 50, "Test")
        self.db.save_menu_item(item)
        retrieved = self.db.get_menu_item("TEST001")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved['name'], "Test Item")
    
    def test_save_student(self):
        """Test saving student"""
        result = self.db.save_student("STU001", "Test Student", "test@email.com", "10A")
        self.assertTrue(result)
    
    def test_generate_order_id(self):
        """Test order ID generation"""
        order_id = self.db.generate_order_id()
        self.assertIsNotNone(order_id)
        self.assertTrue(order_id.startswith("ORD_"))

class TestOrder(unittest.TestCase):
    """Test order operations"""
    
    def setUp(self):
        self.order = Order("ORD001", "STU001")
    
    def test_add_item(self):
        """Test adding item to order"""
        self.order.add_item("FOOD001", "Samosa", 20, 1)
        self.assertEqual(len(self.order.items), 1)
    
    def test_calculate_total(self):
        """Test calculating total"""
        self.order.add_item("FOOD001", "Samosa", 20, 2)
        self.order.add_item("FOOD002", "Chai", 15, 1)
        total = self.order.calculate_total()
        self.assertEqual(total, 55)
    
    def test_update_status(self):
        """Test updating order status"""
        result = self.order.update_status("confirmed")
        self.assertTrue(result)
        self.assertEqual(self.order.status, "confirmed")
    
    def test_remove_item(self):
        """Test removing item"""
        self.order.add_item("FOOD001", "Samosa", 20, 1)
        self.order.remove_item("FOOD001")
        self.assertEqual(len(self.order.items), 0)

class TestMenuManager(unittest.TestCase):
    """Test menu management"""
    
    def setUp(self):
        self.db = Database("data/test_ordering_system.db")
        self.db.initialize_database()
        self.menu_manager = MenuManager(self.db)
    
    def test_add_menu_item(self):
        """Test adding menu item"""
        item = self.menu_manager.add_menu_item("FOOD001", "Samosa", "Test", 20, "Snacks")
        self.assertIsNotNone(item)
    
    def test_get_available_items(self):
        """Test getting available items"""
        self.menu_manager.add_menu_item("FOOD001", "Samosa", "Test", 20, "Snacks")
        items = self.menu_manager.get_available_items()
        self.assertGreater(len(items), 0)

class TestQRScanner(unittest.TestCase):
    """Test QR scanner"""
    
    def setUp(self):
        self.scanner = QRCodeScanner()
    
    def test_parse_qr_data(self):
        """Test parsing QR data"""
        qr_data = "ITEM_ID:FOOD001|NAME:Samosa|PRICE:20"
        parsed = self.scanner.parse_qr_data(qr_data)
        self.assertEqual(parsed['ITEM_ID'], 'FOOD001')
        self.assertEqual(parsed['NAME'], 'Samosa')
        self.assertEqual(parsed['PRICE'], '20')

class TestMenuItemModel(unittest.TestCase):
    """Test MenuItem model"""
    
    def test_menu_item_creation(self):
        """Test creating menu item"""
        item = MenuItem("FOOD001", "Samosa", "Test", 20, "Snacks")
        self.assertEqual(item.item_id, "FOOD001")
        self.assertEqual(item.price, 20)
    
    def test_menu_item_dict_conversion(self):
        """Test converting menu item to dict"""
        item = MenuItem("FOOD001", "Samosa", "Test", 20, "Snacks")
        item_dict = item.to_dict()
        self.assertIn('item_id', item_dict)
        self.assertIn('name', item_dict)

def run_tests():
    """Run all tests"""
    print("\n" + "="*70)
    print("🧪 RUNNING UNIT TESTS - QR Smart Ordering System")
    print("="*70 + "\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestDatabase))
    suite.addTests(loader.loadTestsFromTestCase(TestOrder))
    suite.addTests(loader.loadTestsFromTestCase(TestMenuManager))
    suite.addTests(loader.loadTestsFromTestCase(TestQRScanner))
    suite.addTests(loader.loadTestsFromTestCase(TestMenuItemModel))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("📊 TEST RESULTS SUMMARY")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✅ ALL TESTS PASSED!")
    else:
        print("\n❌ SOME TESTS FAILED!")
    
    print("="*70 + "\n")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
