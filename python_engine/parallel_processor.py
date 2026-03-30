from concurrent.futures import ThreadPoolExecutor
from ocr_engine import extract_text

def process_parallel(image, boxes):

    def task(box):
        x,y,w,h = box
        crop = image[y:y+h, x:x+w]
        return (box, extract_text(crop))

    with ThreadPoolExecutor(max_workers=8) as ex:
        return list(ex.map(task, boxes))