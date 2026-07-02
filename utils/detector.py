import re

def detect_sensitive_data(text):

    patterns = {

        "Email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",

        "Phone": r"\b[6-9]\d{9}\b",

        "PAN": r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",

        "Aadhaar": r"\b\d{12}\b",

        "Employee ID": r"\bEMP\d{3}\b",

        "IFSC": r"\b[A-Z]{4}0[A-Z0-9]{6}\b",

        "Credit Card": r"\b(?:\d{16}|\d{4}[- ]\d{4}[- ]\d{4}[- ]\d{4})\b",

        "API Key": r"sk_live_[A-Za-z0-9_]+",

        "Password": r"Password\s*:\s*\S+",

        "Bank Account": r"\b\d{14,18}\b"
    }

    results = {}

    for key, pattern in patterns.items():

        matches = re.findall(pattern, text)

        results[key] = matches

    return results