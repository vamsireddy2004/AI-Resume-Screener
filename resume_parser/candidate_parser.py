import re


def extract_email(text):

    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

    return match.group(0) if match else ""


def extract_phone(text):

    match = re.search(r"(\+91[\s-]?)?[6-9]\d{9}", text)

    return match.group(0) if match else ""


def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line) > 3 and len(line.split()) <= 4:

            if not any(char.isdigit() for char in line):

                if "@" not in line:

                    return line

    return ""

def extract_experience(text):

    text = text.lower()

    import re

    match = re.search(r'(\d+)\+?\s*(years?|yrs?)', text)

    if match:
        return match.group(0)

    if "fresher" in text:
        return "Fresher"

    return ""

def extract_education(text):

    text = text.lower()

    education_list = [
        "ph.d",
        "phd",
        "m.tech",
        "mtech",
        "m.e",
        "mba",
        "mca",
        "b.tech",
        "btech",
        "b.e",
        "bca",
        "b.sc",
        "bsc",
        "b.com",
        "bcom",
        "intermediate",
        "12th",
        "10th"
    ]

    for education in education_list:

        if education in text:
            return education.upper()

    return ""