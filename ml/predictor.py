import joblib

from ml.preprocess import clean_resume


# Load Saved Files
model = joblib.load("models/resume_classifier.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")
label_encoder = joblib.load("models/label_encoder.pkl")


def predict_resume_category(resume_text):

    cleaned_text = clean_resume(resume_text)

    vector = tfidf.transform([cleaned_text])

    prediction = model.predict(vector)[0]

    probabilities = model.predict_proba(vector)

    confidence = max(probabilities[0]) * 100

    category = label_encoder.inverse_transform([prediction])[0]

    return category, round(confidence, 2)