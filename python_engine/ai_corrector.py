from difflib import get_close_matches

TARGET = ["दुबे", "मानिकपुरी", "मिश्रा", "दास"]

def correct(name):
    words = name.split()
    result = []

    for w in words:
        match = get_close_matches(w, TARGET, n=1, cutoff=0.6)
        result.append(match[0] if match else w)

    return " ".join(result)