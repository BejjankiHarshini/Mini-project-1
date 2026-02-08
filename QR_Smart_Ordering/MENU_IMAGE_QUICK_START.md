# 🖼️ QUICK GUIDE - ADD YOUR MENU IMAGE

## Where to Put Your Picture (Easiest Method)

### 📁 Folder Path
```
c:\Users\bejja\Mini project 1\QR_Smart_Ordering\data\images\
```

✅ **This folder already exists!** (Just created)

---

## 🎯 3 Simple Steps

### Step 1: Save Your Image
**You have:** A picture of your canteen menu (phone camera, screenshot, etc.)

**Do this:**
1. Right-click on image
2. Select "Save image as"
3. Save to: `data\images\` folder
4. Name it: `menu.png` (or `menu.jpg`)

**Result:** File is now at:
```
c:\Users\bejja\Mini project 1\QR_Smart_Ordering\data\images\menu.png
```

### Step 2: Tell the System About It
**Edit:** `config/menu_config.py`

**Add at the very top:**
```python
# Menu Image Path
MENU_IMAGE_PATH = "data/images/menu.png"
```

**Save the file.**

### Step 3: Run Application
```bash
python main.py
```

**Done!** ✅

---

## 📸 Quick Visual

### Your File Location
```
📁 c:\Users\bejja\Mini project 1\QR_Smart_Ordering\
   📁 data\
      📁 images\               ← YOUR IMAGE GOES HERE!
         🖼️ menu.png          ← Your canteen menu picture
      📁 qr_codes\
      📁 backups\
   📁 config\
      📄 menu_config.py        ← Edit this file
```

---

## 💻 How to Save Your Image

### Option A: From Your Phone
1. Email image to yourself
2. Download on computer
3. Save to: `data\images\`
4. Name: `menu.png`

### Option B: Screenshot
1. Take screenshot of digital menu
2. Save to: `data\images\`
3. Name: `menu.png`

### Option C: Physical Menu
1. Take phone photo
2. Transfer to computer
3. Save to: `data\images\`
4. Name: `menu.png`

### Option D: Existing File
1. Right-click → Copy
2. Navigate to: `data\images\`
3. Right-click → Paste
4. Done!

---

## ✅ What Happens After Setup

```
Your image is saved to: data/images/menu.png
                              ↓
You edit config/menu_config.py and add path
                              ↓
You run: python main.py
                              ↓
System loads your image
                              ↓
Image available in app
                              ↓
Students can see your menu! 🎉
```

---

## 🎨 Optional: Show Image in Dashboard

If you want the image to display in the student dashboard:

**In `menu_config.py`, add:**
```python
# Menu Display Settings
MENU_IMAGE_PATH = "data/images/menu.png"
SHOW_MENU_IMAGE = True        # Display image in UI
MENU_IMAGE_WIDTH = 400        # Pixel width
MENU_IMAGE_HEIGHT = 300       # Pixel height
```

---

## 📋 File Requirements

| Requirement | Details |
|-------------|---------|
| **Location** | `data/images/` |
| **Filename** | `menu.png` or `menu.jpg` |
| **Format** | PNG, JPG, or JPEG |
| **Size** | Any size (will resize automatically) |
| **Quality** | Any (JPG recommended for photos) |

---

## 🔄 To Update Menu Image Later

Just replace the file!

```
1. Get new menu image
2. Save to: data/images/menu.png
3. It replaces the old one automatically
4. Run: python main.py
5. New image displays!
```

---

## ❓ FAQ

**Q: What if I don't have the image as a file?**
A: Take a screenshot or photo and save it

**Q: Can I use different image sizes?**
A: Yes! System handles any size

**Q: What if file is corrupted?**
A: Use a different image or try PNG format

**Q: Can I have multiple images?**
A: Yes, create different files:
```
data/images/menu.png
data/images/menu_old.png
data/images/canteen.jpg
```

**Q: Where exactly is the folder?**
A: Open File Explorer and go to:
```
This PC → C: → Users → bejja → Mini project 1 → QR_Smart_Ordering → data → images
```

---

## 🚀 Ready? Let's Go!

1. ✅ Image folder created: `data/images/`
2. ⏳ Save your menu image there
3. ⏳ Edit `config/menu_config.py`
4. ⏳ Add: `MENU_IMAGE_PATH = "data/images/menu.png"`
5. ⏳ Run: `python main.py`

---

## 📞 Need Visual Help?

**See complete guide:** `HOW_TO_ADD_MENU_IMAGE.md`

**Detailed instructions included for:**
- Uploading from phone
- Taking screenshots
- File format recommendations
- Troubleshooting

---

**Your menu image folder is ready! 📸 Start adding files now!**
