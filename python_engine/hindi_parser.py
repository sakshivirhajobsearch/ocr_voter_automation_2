import re

def extract_fields(text):
    data = {}

    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)

    # NAME
    name_match = re.search(r"निर्वाचक का नाम\s*:\s*([^\|]+)", text)
    if name_match:
        data["name"] = re.split(r"(पिता|पति|उम्र|लिंग|मकान संख्या)", name_match.group(1))[0].strip()

    # FATHER
    father_match = re.search(r"(पिता|पति) का नाम\s*:\s*([^\n]+)", text)
    if father_match:
        father = father_match.group(2)
        father = re.split(r"(मकान संख्या|उम्र|लिंग)", father)[0].strip()
        data["father"] = father

    # HOUSE
    house_match = re.search(r"मकान संख्या\s*:\s*([^\n]+)", text)
    if house_match:
        house = house_match.group(1)
        house = re.split(r"(फोटो|उम्र|लिंग)", house)[0].strip()
        house = house.replace("O", "0").replace("o", "0")
        data["house"] = house
    else:
        data["house"] = "N/A"

    # AGE
    age_match = re.search(r"उम्र\s*:\s*(\d{1,2})", text)
    if age_match:
        data["age"] = age_match.group(1)

    # GENDER
    gender_match = re.search(r"(पुरुष|महिला)", text)
    if gender_match:
        data["gender"] = gender_match.group(1)

    # EPIC
    epic_match = re.search(r"[A-Z]{3}[0-9]{7}", text)
    if epic_match:
        data["epic"] = epic_match.group(0)

    return data