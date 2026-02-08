# 🎯 QR CODE SETUP - COMPLETE GUIDE

## ✅ YOUR QR CODE IS READY!

The master QR code has been created here:
```
C:\Users\bejja\Mini project 1\QR_Smart_Ordering\data\qr_codes\MAIN_QR_CODE.png
```

---

## 📋 FOLLOW THESE STEPS:

### STEP 1️⃣: START THE WEB SERVER
Open a terminal/PowerShell and run:
```bash
cd "c:\Users\bejja\Mini project 1\QR_Smart_Ordering"
python web_server.py
```

You should see:
```
[INFO] QR Smart Ordering System - Web Server
[INFO] Access at: http://localhost:5000
```

✅ **Keep this running while scanning QR codes!**

---

### STEP 2️⃣: OPEN THE QR CODE IMAGE
Navigate to the folder and open the QR code:
```
data/qr_codes/MAIN_QR_CODE.png
```

Double-click the file to open it in your default image viewer.

---

### STEP 3️⃣: SCAN WITH YOUR PHONE
1. Open your phone's **Camera app**
2. Point at the QR code on your screen (or printed copy)
3. A notification will appear
4. Tap the notification to open the website
5. You'll see the ordering menu! 🎉

---

## ⚠️ IMPORTANT REQUIREMENTS:

- ✅ **Web server must be running** (`python web_server.py`)
- ✅ **Your phone must be on the SAME WiFi network** as your computer
- ✅ **Your computer IP is:** `192.168.1.42`
- ✅ **The QR code opens:** `http://192.168.1.42:5000`

---

## 🧪 TESTING:

### Test on Desktop:
1. Open web browser
2. Go to: `http://localhost:5000`
3. You should see the menu

### Test on Phone (same WiFi):
1. Open web browser on phone
2. Go to: `http://192.168.1.42:5000`
3. You should see the menu

### If Neither Works:
Check:
- [ ] Is web server running? (`python web_server.py`)
- [ ] Are you on the same WiFi network?
- [ ] Can you ping your computer from phone?
- [ ] Is port 5000 blocked by firewall?

---

## 📁 ALL YOUR QR CODES:

**Main QR Code (Use This!):**
- `data/qr_codes/MAIN_QR_CODE.png` ← **Scan this one**

**Individual Item QR Codes:**
- `data/qr_codes/QR_None_Chai.png`
- `data/qr_codes/QR_None_Coffee.png`
- `data/qr_codes/QR_None_Pizza.png`
- ... and 57 more items

---

## 🚀 QUICK COMMANDS:

**Start Server:**
```bash
python web_server.py
```

**Regenerate QR Codes:**
```bash
python generate_qr_codes.py
```

**Verify Setup:**
```bash
python verify_qr_setup.py
```

---

## 💡 TIPS:

- Print the MAIN_QR_CODE.png for a physical copy
- Each item also has its own QR code for scanning individual products
- All QR codes are updated to your network IP: `192.168.1.42`
- The website auto-detects your IP and generates QR codes accordingly

---

**Ready? Start the server and scan! 📱**
