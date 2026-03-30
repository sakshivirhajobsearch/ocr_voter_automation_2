# 🔥 FINAL CONFIG (FULLY FIXED)

import os

# ✅ Detect correct Tesseract path automatically
TESSERACT_PATH = None

if os.path.exists(r"C:\Program Files\Tesseract-OCR\tesseract.exe"):
    TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

elif os.path.exists(r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"):
    TESSERACT_PATH = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

else:
    raise RuntimeError("❌ Tesseract not found. Install it first.")

# ✅ Detect tessdata path
if "Program Files (x86)" in TESSERACT_PATH:
    TESSDATA_PATH = r"C:\Program Files (x86)\Tesseract-OCR\tessdata"
else:
    TESSDATA_PATH = r"C:\Program Files\Tesseract-OCR\tessdata"

# ✅ Poppler path (adjust if needed)
POPPLER_PATH = r"C:\poppler\Library\bin"

# ✅ Target surnames
TARGET_NAMES = ["दुबे", "मानिकपुरी", "मिश्रा", "दास"]