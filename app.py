from resume_parser.parser import extract_text_from_pdf
from flask import Flask, render_template, request
from services.prediction_service import predict
import os

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return "No file selected"

    file = request.files["resume"]

    if file.filename == "":
        return "Please choose a file"

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(file_path)

    resume_text = extract_text_from_pdf(file_path)

    predicted_category, confidence, skills = predict(resume_text)

    return render_template(
    "result.html",
    filename=file.filename,
    prediction=predicted_category,
    confidence=confidence,
    skills=skills,
    resume_text=resume_text
)

if __name__ == "__main__":
    app.run(debug=True)