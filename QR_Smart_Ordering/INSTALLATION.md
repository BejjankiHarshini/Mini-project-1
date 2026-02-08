# INSTALLATION GUIDE

## System Requirements

### Minimum Requirements
- **OS**: Windows 7 or higher, Linux, or macOS
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum
- **Storage**: 500MB free space
- **Display**: 1024x768 or higher resolution

### Recommended Requirements
- **OS**: Windows 10+, Ubuntu 20.04+, or macOS 10.15+
- **Python**: 3.10 or higher
- **RAM**: 4GB or higher
- **Storage**: 1GB free space
- **Display**: 1920x1080 or higher resolution
- **Webcam**: For QR code scanning (optional)

## Installation Steps

### Step 1: Download and Extract Project
1. Download the project folder or clone from repository
2. Extract to desired location (e.g., `C:\Users\YourName\Mini project 1\QR_Smart_Ordering`)

### Step 2: Install Python
1. Download Python 3.8+ from https://www.python.org/downloads/
2. During installation, **check "Add Python to PATH"**
3. Verify installation:
   ```bash
   python --version
   ```

### Step 3: Create Virtual Environment (Optional but Recommended)
Navigate to project directory and create virtual environment:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install all required packages:
- qrcode[pil] - QR code generation
- opencv-python - Computer vision
- pyzbar - QR decoding
- flask - Web framework
- Pillow - Image processing
- And more...

### Step 5: Initialize Database
Run the initialization script to create database and sample data:

```bash
python src/database/db_init.py
```

Or run the demo script to see the system in action:
```bash
python demo.py
```

### Step 6: Launch Application
Start the main application:
```bash
python main.py
```

The login window will appear with options to access:
- 👤 Student Dashboard
- ⚙️ Admin Dashboard
- 🔲 Generate QR Codes

## Troubleshooting

### Issue: Python not found
**Solution:**
- Ensure Python is installed and added to PATH
- Try using `python3` instead of `python`
- Restart terminal after Python installation

### Issue: Module not found error
**Solution:**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check virtual environment is activated
- Run `pip list` to verify installations

### Issue: Database error
**Solution:**
- Delete `data/ordering_system.db` and reinitialize
- Run `python src/database/db_init.py`
- Check folder permissions

### Issue: Webcam not working
**Solution:**
- Check camera is connected and working
- Verify no other app is using camera
- Try different camera index (modify in code)
- Camera is optional - can use manual selection

### Issue: GUI doesn't display properly
**Solution:**
- Update tkinter: `pip install --upgrade tk`
- Check display resolution and scaling
- Try running on different display

### Issue: Permission denied errors
**Solution:**
- Run terminal/command prompt as administrator
- Check folder permissions
- On Linux: use `chmod` to modify permissions

## Verification

After installation, verify everything works:

1. **Check Python:**
   ```bash
   python --version
   ```

2. **Check Dependencies:**
   ```bash
   python -c "import qrcode; import cv2; import pyzbar; print('✓ All packages installed')"
   ```

3. **Check Database:**
   ```bash
   python src/database/db_init.py
   ```

4. **Run Tests:**
   ```bash
   python test_app.py
   ```

5. **Run Demo:**
   ```bash
   python demo.py
   ```

## Project Structure After Installation

```
QR_Smart_Ordering/
├── src/
│   ├── qr_module/
│   ├── order_system/
│   ├── database/
│   ├── ui/
│   └── __init__.py
├── data/
│   ├── ordering_system.db      (Created after init)
│   ├── qr_codes/               (Generated QR codes)
│   └── backups/
├── config/
│   ├── config.py
│   └── __init__.py
├── main.py                      (Main application)
├── demo.py                      (Demo script)
├── test_app.py                  (Tests)
├── requirements.txt
├── README.md
├── INSTALLATION.md
├── USAGE_GUIDE.md
├── REQUIREMENTS.md
└── OUTPUT.md
```

## First Time Setup Checklist

- [ ] Python 3.8+ installed
- [ ] Project folder extracted/cloned
- [ ] Virtual environment created (optional)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`python src/database/db_init.py`)
- [ ] Tests passing (`python test_app.py`)
- [ ] Application launches (`python main.py`)
- [ ] Student Dashboard accessible
- [ ] Admin Dashboard accessible with (admin/admin123)
- [ ] QR codes generated in `data/qr_codes/` folder

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Review TROUBLESHOOTING section above
3. Check console output for details
4. Verify all dependencies are installed
5. Ensure database is initialized

## Next Steps

After installation:
1. Read USAGE_GUIDE.md for detailed usage instructions
2. Review sample credentials in README.md
3. Run demo.py to see system features
4. Create test orders in Student Dashboard
5. Explore Admin Dashboard for management features

---
**Last Updated**: February 2026
