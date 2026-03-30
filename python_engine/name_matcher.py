from difflib import SequenceMatcher

TARGET = ["दुबे", "मानिकपुरी", "मिश्रा", "दास"]

def match_name(text):
    words = text.split()

    for w in words:
        for t in TARGET:
            if t in w or SequenceMatcher(None, w, t).ratio() > 0.6:
                return True
    return False