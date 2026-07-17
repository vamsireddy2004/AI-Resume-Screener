import re

SKILL_PATTERNS = {
    "Programming Languages": {
        "Python": [r"\bpython\b"],
        "Java": [r"\bjava\b(?!script)"],
        "JavaScript": [r"\bjavascript\b", r"\bjs\b"],
        "C": [r"\bc\b"],
        "C++": [r"\bc\+\+\b"],
        "SQL": [r"\bsql\b"],
    },

    "Frameworks": {
        "Flask": [r"\bflask\b"],
        "Django": [r"\bdjango\b"],
    },

    "Databases": {
        "SQL Server": [r"\bsql\s*server\b"],
        "MySQL": [r"\bmysql\b"],
    },

    "Data Science": {
        "Machine Learning": [r"\bmachine\s+learning\b"],
        "Deep Learning": [r"\bdeep\s+learning\b"],
        "Data Science": [r"\bdata\s+science\b"],
        "Pandas": [r"\bpandas\b"],
        "NumPy": [r"\bnumpy\b"],
        "Scikit-Learn": [r"\bscikit[- ]learn\b"],
        "TensorFlow": [r"\btensorflow\b"],
        "Keras": [r"\bkeras\b"],
    },

    "Web Technologies": {
        "HTML": [r"\bhtml\b"],
        "CSS": [r"\bcss\b"],
    },

    "Tools": {
        "Git": [r"\bgit\b"],
        "GitHub": [r"\bgithub\b"],
        "Power BI": [r"\bpower\s*bi\b"],
        "Excel": [r"\b(ms\s*)?excel\b"],
        "Tableau": [r"\btableau\b"],
    },

    "APIs": {
        "REST API": [r"\brest\s*apis?\b"],
    }
}


def extract_skills(resume_text):

    resume_text = resume_text.lower()

    categorized_skills = {}

    for category, skills in SKILL_PATTERNS.items():

        detected = []

        for skill, patterns in skills.items():

            for pattern in patterns:

                if re.search(pattern, resume_text):

                    detected.append(skill)
                    break

        if detected:
            categorized_skills[category] = sorted(detected)

    return categorized_skills