from flask import Flask
import os
import numpy as np
from threading import Lock

from pdf_reader import read_pdf
from grid_detector import detect_grids
from parallel_processor import process_parallel
from hindi_parser import extract_fields
from ai_corrector import correct
from formatter import format_output

# ✅ DEFINE APP FIRST
app = Flask(__name__)

lock = Lock()


def detect_column(x, width):
    if x < width / 3:
        return 1
    elif x < 2 * width / 3:
        return 2
    return 3


@app.route("/")
def home():
    return "OCR API Running ✅"


@app.route("/process")
def process():

    if not lock.acquire(blocking=False):
        return "⚠️ OCR already running..."

    try:
        print("\n🔥 PROCESS STARTED", flush=True)

        results = []
        folder = os.path.abspath("../input_pdfs")
        output_folder = os.path.abspath("../output")

        os.makedirs(output_folder, exist_ok=True)

        files = [f for f in os.listdir(folder) if f.endswith(".pdf")]

        print("📂 FILES:", len(files), flush=True)

        for file in files:
            print(f"\n📄 Processing: {file}", flush=True)

            pages = read_pdf(os.path.join(folder, file))

            for i, page in enumerate(pages):

                if i < 2:
                    continue

                img = np.array(page)
                boxes = detect_grids(img)

                processed = process_parallel(img, boxes)

                h, w = img.shape[:2]

                for idx, (box, text) in enumerate(processed):

                    data = extract_fields(text)

                    if "name" in data:
                        data["name"] = correct(data["name"])

                        record = {
                            "grid": idx + 1,
                            "file": file,
                            "page": i + 1,
                            "column": detect_column(box[0], w),
                            "name": data.get("name", "N/A"),
                            "epic": data.get("epic", "N/A"),
                            "father": data.get("father", "N/A"),
                            "house": data.get("house", "N/A"),
                            "age": data.get("age", "N/A"),
                            "gender": data.get("gender", "N/A"),
                        }

                        results.append(record)

        print("📊 TOTAL RECORDS:", len(results), flush=True)

        final_output = format_output(results)

        # ✅ PRINT OUTPUT
        print("\n🔥 FINAL OUTPUT:\n", flush=True)
        print(final_output, flush=True)

        # ✅ SAVE OUTPUT
        output_file = os.path.join(output_folder, "ocr_output.txt")

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(final_output)

        print(f"\n💾 Saved to: {output_file}", flush=True)

        return final_output

    except Exception as e:
        print("❌ ERROR:", str(e), flush=True)
        return f"❌ ERROR: {str(e)}"

    finally:
        lock.release()


if __name__ == "__main__":
    print("🚀 Flask Started at http://localhost:5000")
    app.run(host="0.0.0.0", port=5000)