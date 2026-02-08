# 🎬 QUICK START - Run Your System NOW!

## 30 Seconds to See It Working

### **Step 1: Open Terminal**
```bash
cd "c:\Users\bejja\Mini project 1\QR_Smart_Ordering"
python main.py
```

### **Step 2: Click "Student Dashboard"** (Green Button)

### **Step 3: Enter Student ID**
Type: `STU001`

### **Step 4: Click "Skip & Browse Menu"**
(Or click "Start QR Scanner" if you want to test QR functionality)

### **Step 5: Select Items**
- Click "Samosa" → Click "Add to Cart"
- Click "Chai" → Click "Add to Cart"  
- Click "Pizza" → Click "Add to Cart"

### **Step 6: See Cart**
Right panel shows:
```
Samosa    Qty: 1    ₹20
Chai      Qty: 1    ₹15
Pizza     Qty: 1    ₹50
──────────────────────
Total: ₹85.00
```

### **Step 7: Click "Checkout"**

### **Step 8: Select Payment Method**
Choose: "💵 Cash on Delivery" (default)
Click: "✅ Confirm Payment"

### **Step 9: See Your Receipt!** 🎉

```
╔═══════════════════════════════════════════════╗
║     SMART ORDERING SYSTEM - RECEIPT          ║
╚═══════════════════════════════════════════════╝

Order ID:           ORD-20260207-00001
Student ID:         STU001
Date & Time:        2026-02-07 14:35:22

───────────────────────────────────────────────
Items Ordered:
───────────────────────────────────────────────
Samosa                         x1  ₹20.00
Chai                           x1  ₹15.00
Pizza                          x1  ₹50.00

───────────────────────────────────────────────
Subtotal:                       ₹85.00
Taxes (if any):                 ₹0.00
───────────────────────────────────────────────
TOTAL AMOUNT:                   ₹85.00

───────────────────────────────────────────────
🎟️  TOKEN NUMBER: TOK-070226-0001
───────────────────────────────────────────────

Payment Method:     Cash on Delivery
Status:             Pending

───────────────────────────────────────────────
Thank you for your order!
Please keep this receipt for reference.
═══════════════════════════════════════════════
```

---

## 🎯 What You Just Did

✅ **Scanned/Accessed Menu** - Viewed available food items
✅ **Selected Items** - Added Samosa, Chai, Pizza to cart
✅ **Generated Cart** - Total calculated: ₹85
✅ **Selected Payment** - Chose Cash on Delivery
✅ **Generated Token** - Automatic unique token: **TOK-070226-0001**
✅ **Got Receipt** - Complete order receipt with token

---

## 🔄 Test Again with Different Items

### **Order 2:**
1. Click "🔄 New Order" on summary tab
2. Enter different student ID: `STU002`
3. Skip to menu
4. Add: Idli, Coffee, Sandwich
5. Checkout with any payment method
6. Get token: **TOK-070226-0002** (Counter auto-increments!)

### **Order 3:**
Same process - token will be: **TOK-070226-0003**

---

## ✅ Verification Checklist

After running the system:

- [ ] **Login window appears** - Select role (Student/Admin)
- [ ] **Student Dashboard loads** - Tabs visible (Scan QR, Menu, Summary)
- [ ] **Menu displays** - All 8 items show with categories
- [ ] **Cart works** - Items add/remove correctly
- [ ] **Total calculates** - Amounts are correct
- [ ] **Payment dialog shows** - All 4 payment methods visible
- [ ] **Receipt displays** - With token number
- [ ] **Token is unique** - Different for each order
- [ ] **Token format correct** - TOK-DDMMYY-XXXX
- [ ] **Admin dashboard works** - Orders and statistics visible

---

## 🎓 Expected Workflow

```
1. Run: python main.py
   ↓
2. Login: Click "Student Dashboard"
   ↓
3. Enter Student ID: STU001
   ↓
4. Browse Menu: Click "Skip & Browse Menu"
   ↓
5. Add Items: Select items and add to cart
   ↓
6. View Cart: Right panel shows items and total
   ↓
7. Checkout: Click "Checkout"
   ↓
8. Payment: Select payment method
   ↓
9. Token Generated: TOK-070226-0001
   ↓
10. Receipt: View order summary with token
```

---

**Ready to run?**

```bash
python main.py
```

Click "Student Dashboard" and start ordering! 🍔🎟️
