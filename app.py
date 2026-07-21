from resume_parser.parser import extract_text_from_pdf
from services.matching_service import (
    calculate_match_score,
    get_recommendation,
    compare_skills,
    rank_candidates
)
from services.candidate_service import (
    save_candidate,
    get_all_candidates,
    get_all_candidate_details,
    get_dashboard_stats,
    delete_candidate,
    get_candidate_by_id,
    candidate_exists
)
from services.candidate_service import (
    save_candidate,
    get_all_candidates,
    get_all_candidate_details,
    get_dashboard_stats,
    delete_candidate,
    get_candidate_by_id,
    get_category_distribution,
    get_top_skills
)
import os
from werkzeug.utils import secure_filename
from database.db import get_connection
from flask import Flask, render_template, request,redirect,send_file
from services.candidate_service import (
    save_candidate,
    get_all_candidates,
    get_all_candidate_details,
    get_dashboard_stats,
    delete_candidate,
    get_candidate_by_id
)
from services.prediction_service import predict

from resume_parser.candidate_parser import (
    extract_name,
    extract_email,
    extract_phone,
    extract_education,
    extract_experience
)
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

    full_name = extract_name(resume_text)

    email = extract_email(resume_text)

    phone = extract_phone(resume_text)
    education = extract_education(resume_text)
    experience = extract_experience(resume_text)

    predicted_category, confidence, skills = predict(resume_text)

    if candidate_exists(email):

        return render_template(
            "result.html",
            filename=file.filename,
            prediction=predicted_category,
            confidence=confidence,
            skills=skills,
            resume_text=resume_text,
            message="Candidate already exists in the database."
        )

    save_candidate(
    full_name,
    email,
    phone,
    education,
    experience,
    predicted_category,
    confidence,
    ", ".join(
        skill
        for category in skills.values()
        for skill in category
    ),
    resume_text,
    file.filename,
    file_path
)

    return render_template(
    "result.html",
    filename=file.filename,
    prediction=predicted_category,
    confidence=confidence,
    skills=skills,
    resume_text=resume_text
)
@app.route("/test-db")
def test_db():

    try:

        conn = get_connection()

        conn.close()

        return "✅ SQL Server Connected Successfully!"

    except Exception as e:

        return f"Connection Failed: {e}"
@app.route("/dashboard")
def dashboard():

    search = request.args.get("search", "")
    category = request.args.get("category", "All")

    candidates = get_all_candidates(search, category)
    stats = get_dashboard_stats()

    category_labels, category_values = get_category_distribution()
    skill_labels, skill_values = get_top_skills()
    print(category_labels)
    print(category_values)

    print(skill_labels)
    print(skill_values)
    return render_template(
    "dashboard.html",
    candidates=candidates,
    stats=stats,
    search=search,
    category=category,
    category_labels=category_labels,
    category_values=category_values,
    skill_labels=skill_labels,
    skill_values=skill_values
)
@app.route("/delete/<int:candidate_id>")
def delete(candidate_id):

    delete_candidate(candidate_id)

    return redirect("/dashboard")
@app.route("/candidate/<int:candidate_id>")
def view_candidate(candidate_id):

    candidate = get_candidate_by_id(candidate_id)

    return render_template(
        "candidate_details.html",
        candidate=candidate
    )
@app.route("/match/<int:candidate_id>", methods=["GET", "POST"])
def match_resume(candidate_id):

    candidate = get_candidate_by_id(candidate_id)

    score = None
    final_score = None
    recommendation = None
    matching_skills = []
    missing_skills = []
    skill_coverage = 0

    if request.method == "POST":

        job_description = request.form["job_description"]

        # Resume Similarity
        score = calculate_match_score(
            candidate.ResumeText,
            job_description
        )

        # Skill Comparison
        matching_skills, missing_skills = compare_skills(
            candidate.ResumeText,
            job_description
        )

        total_skills = len(matching_skills) + len(missing_skills)

        if total_skills == 0:
            skill_coverage = 0
        else:
            skill_coverage = round(
                (len(matching_skills) / total_skills) * 100,
                2
            )

        # Final ATS Score
        final_score = round(
            (0.30 * score) +
            (0.70 * skill_coverage),
            2
        )

        recommendation = get_recommendation(final_score)

    return render_template(
        "match_resume.html",
        candidate=candidate,
        score=score,
        final_score=final_score,
        recommendation=recommendation,
        matching_skills=matching_skills,
        missing_skills=missing_skills,
        skill_coverage=skill_coverage
    )

@app.route("/rank-candidates", methods=["GET", "POST"])
def rank_all_candidates():

    ranked_candidates = []

    if request.method == "POST":

        job_description = request.form["job_description"]

        candidates = get_all_candidate_details()

        ranked_candidates = rank_candidates(
            candidates,
            job_description
        )

    return render_template(
        "rank_candidates.html",
        ranked_candidates=ranked_candidates
    )
@app.route("/download-resume/<int:candidate_id>")
def download_resume(candidate_id):

    candidate = get_candidate_by_id(candidate_id)

    if candidate is None:
        return "Candidate not found"

    resume_path = candidate.ResumePath

    if not resume_path or not os.path.exists(resume_path):
        return "Resume file not found"

    return send_file(
        resume_path,
        as_attachment=True
    )
if __name__ == "__main__":
    app.run(debug=True)