import re

def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    return match.group(0) if match else None

def extract_phone(text):
    match = re.search(r"(\+\d{1,3}[- ]?)?\d{10}", text)
    return match.group(0) if match else None
