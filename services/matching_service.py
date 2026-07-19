from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from ml.skill_extractor import extract_skills

def calculate_match_score(resume_text, job_description):

    documents = [resume_text, job_description]

    tfidf = TfidfVectorizer(stop_words="english")

    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)
def get_recommendation(score):

    if score >= 90:
        return "Highly Recommended"

    elif score >= 70:
        return "Recommended"

    else:
        return "Needs Review"
    
import re


def compare_skills(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    resume_set = set()
    jd_set = set()

    # Resume skills
    for category in resume_skills.values():
        for skill in category:
            resume_set.add(skill)

    # Job description skills
    for category in jd_skills.values():
        for skill in category:
            jd_set.add(skill)

    matching = sorted(resume_set & jd_set)
    missing = sorted(jd_set - resume_set)

    return matching, missing

def rank_candidates(candidates, job_description):

    ranked_candidates = []

    for candidate in candidates:

        similarity_score = calculate_match_score(
            candidate["ResumeText"],
            job_description
        )

        matching_skills, missing_skills = compare_skills(
            candidate["ResumeText"],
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

        final_score = round(
            (0.30 * similarity_score) +
            (0.70 * skill_coverage),
            2
        )

        recommendation = get_recommendation(final_score)

        ranked_candidates.append({
            "id": candidate["CandidateID"],
            "name": candidate["FullName"],
            "category": candidate["PredictedCategory"],
            "score": final_score,
            "similarity": similarity_score,
            "skill_coverage": skill_coverage,
            "matching_skills": len(matching_skills),
            "missing_skills": len(missing_skills),
            "recommendation": recommendation
        })

    ranked_candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_candidates