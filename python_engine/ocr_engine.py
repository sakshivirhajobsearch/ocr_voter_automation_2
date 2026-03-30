import pytesseract
import os
from config import TESSERACT_PATH, TESSDATA_PATH

# ✅ Set executable
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

# ✅ Set tessdata path
os.environ["TESSDATA_PREFIX"] = TESSDATA_PATH


def extract_text(img):
    return pytesseract.image_to_string(
        img,
        lang="hin+eng",
        config="--oem 3 --psm 6"
    )