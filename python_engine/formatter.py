def format_output(data):
    output = ""

    for d in data:
        output += (
            "---------------------------------\n"
            f"ग्रिड नंबर : {d.get('grid')}\n"
            f"फ़ाइल का नाम : {d.get('file')}\n"
            f"पेज नंबर : {d.get('page')}\n"
            f"कॉलम : {d.get('column')}\n"
            f"निर्वाचक का नाम : {d.get('name')}\n"
            "विवरण :\n"
            f"   EPIC number : {d.get('epic')}\n"
            f"   पिता or पति का नाम : {d.get('father')}\n"
            f"   मकान संख्या : {d.get('house')}\n"
            f"   उम्र : {d.get('age')}\n"
            f"   लिंग : {d.get('gender')}\n"
            "---------------------------------\n"
        )

    return output if output else "❌ No valid records found"