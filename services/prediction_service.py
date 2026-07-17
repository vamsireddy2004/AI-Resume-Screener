from ml.predictor import predict_resume_category
from ml.skill_extractor import extract_skills


def predict(resume_text):

    category, confidence = predict_resume_category(resume_text)

    skills = extract_skills(resume_text)

    return category, confidence, skills