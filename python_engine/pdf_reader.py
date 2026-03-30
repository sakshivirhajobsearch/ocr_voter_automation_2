from pdf2image import convert_from_path
import os

try:
    from config import POPPLER_PATH
except ImportError:
    POPPLER_PATH = None


def read_pdf(pdf_path):
    """
    Convert PDF into list of images (one per page)
    Works with or without explicit POPPLER_PATH
    """

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"❌ PDF not found: {pdf_path}")

    try:
        # ✅ Case 1: POPPLER_PATH is defined and exists
        if POPPLER_PATH and os.path.exists(POPPLER_PATH):
            images = convert_from_path(pdf_path, poppler_path=POPPLER_PATH)

        # ✅ Case 2: Poppler already added to system PATH
        else:
            images = convert_from_path(pdf_path)

        return images

    except Exception as e:
        raise RuntimeError(
            f"\n❌ PDF reading failed.\n"
            f"👉 Check Poppler installation.\n"
            f"👉 Expected path: {POPPLER_PATH}\n"
            f"👉 Error: {str(e)}"
        )