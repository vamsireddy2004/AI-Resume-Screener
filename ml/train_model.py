import pandas as pd
import joblib

from ml.preprocess import clean_resume

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score


# ===========================
# Load Dataset
# ===========================

df = pd.read_csv("dataset/UpdatedResumeDataSet.csv")

print("Dataset Loaded Successfully")


# ===========================
# Clean Resume Text
# ===========================

df["Resume"] = df["Resume"].apply(clean_resume)


# ===========================
# Encode Categories
# ===========================

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(df["Category"])


# ===========================
# Convert Text into Numbers
# ===========================

tfidf = TfidfVectorizer(stop_words="english")

X = tfidf.fit_transform(df["Resume"])


# ===========================
# Split Dataset
# ===========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ===========================
# Train Model
# ===========================

model = MultinomialNB()

model.fit(X_train, y_train)


# ===========================
# Test Accuracy
# ===========================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy : {:.2f}%".format(accuracy * 100))


# ===========================
# Save Model
# ===========================

joblib.dump(model, "models/resume_classifier.pkl")

joblib.dump(tfidf, "models/tfidf_vectorizer.pkl")

joblib.dump(label_encoder, "models/label_encoder.pkl")


print("\nModel Saved Successfully")