from database.db import get_connection


def save_candidate(
    full_name,
    email,
    phone,
    education,
    experience,
    category,
    confidence,
    skills,
    resume_text,
    file_name,
    resume_path
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Candidates
        (
            FullName,
            Email,
            Phone,
            Education,
            Experience,
            PredictedCategory,
            Confidence,
            Skills,
            ResumeText,
            FileName,
            ResumePath
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name,
        email,
        phone,
        education,
        experience,
        category,
        confidence,
        skills,
        resume_text,
        file_name,
        resume_path
    ))

    conn.commit()
    conn.close()
def candidate_exists(email):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM Candidates
        WHERE Email = ?
    """, (email,))

    exists = cursor.fetchone()[0] > 0

    conn.close()

    return exists

def get_all_candidates(search="", category="All"):

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM Candidates WHERE 1=1"
    params = []

    if search:
        query += " AND (FullName LIKE ? OR Email LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    if category != "All":
        query += " AND PredictedCategory = ?"
        params.append(category)

    query += " ORDER BY CandidateID DESC"

    cursor.execute(query, params)

    candidates = cursor.fetchall()

    conn.close()

    return candidates


def get_dashboard_stats():

    conn = get_connection()
    cursor = conn.cursor()

    # Total Candidates
    cursor.execute("""
        SELECT COUNT(*)
        FROM Candidates
    """)
    total_candidates = cursor.fetchone()[0]

    # Average Confidence
    cursor.execute("""
        SELECT AVG(Confidence)
        FROM Candidates
    """)
    avg_confidence = cursor.fetchone()[0] or 0

    # Highest Confidence
    cursor.execute("""
        SELECT MAX(Confidence)
        FROM Candidates
    """)
    highest_confidence = cursor.fetchone()[0] or 0

    # Top Category
    cursor.execute("""
        SELECT TOP 1
            PredictedCategory,
            COUNT(*) AS Total
        FROM Candidates
        GROUP BY PredictedCategory
        ORDER BY COUNT(*) DESC
    """)

    result = cursor.fetchone()

    if result:
        top_category = result[0]
        top_category_count = result[1]
    else:
        top_category = "N/A"
        top_category_count = 0

    conn.close()

    return {

        "total_candidates": total_candidates,

        "avg_confidence": round(avg_confidence, 2),

        "highest_confidence": round(highest_confidence, 2),

        "top_category": top_category,

        "top_category_count": top_category_count

    }

def delete_candidate(candidate_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Candidates WHERE CandidateID = ?",
        (candidate_id,)
    )

    conn.commit()
    conn.close()


def get_candidate_by_id(candidate_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM Candidates
        WHERE CandidateID = ?
    """, (candidate_id,))

    candidate = cursor.fetchone()

    conn.close()

    return candidate


def get_all_candidate_details():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Candidates")

    columns = [column[0] for column in cursor.description]

    rows = cursor.fetchall()

    candidates = []

    for row in rows:
        candidates.append(dict(zip(columns, row)))

    conn.close()

    return candidates

from collections import Counter

def get_category_distribution():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            PredictedCategory,
            COUNT(*) AS Total
        FROM Candidates
        GROUP BY PredictedCategory
        ORDER BY Total DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    labels = []
    values = []

    for row in rows:
        labels.append(row[0])
        values.append(row[1])

    return labels, values


def get_top_skills():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT Skills
        FROM Candidates
    """)

    rows = cursor.fetchall()

    conn.close()

    counter = Counter()

    for row in rows:

        if row[0]:

            skills = [
                skill.strip()
                for skill in row[0].split(",")
                if skill.strip()
            ]

            counter.update(skills)

    top = counter.most_common(5)

    labels = [item[0] for item in top]
    values = [item[1] for item in top]

    return labels, values

def get_top_skills():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT Skills FROM Candidates")

    rows = cursor.fetchall()

    conn.close()

    counter = Counter()

    for row in rows:

        if row[0]:

            skills = [
                skill.strip()
                for skill in row[0].split(",")
                if skill.strip()
            ]

            counter.update(skills)

    top = counter.most_common(5)

    labels = [item[0] for item in top]
    values = [item[1] for item in top]

    return labels, values