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

    cursor.execute("SELECT COUNT(*) FROM Candidates")
    total_candidates = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM Candidates
        WHERE PredictedCategory='Data Science'
    """)
    data_science = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM Candidates
        WHERE PredictedCategory='Web Designing'
    """)
    web_design = cursor.fetchone()[0]

    cursor.execute("""
        SELECT AVG(Confidence)
        FROM Candidates
    """)
    avg_confidence = cursor.fetchone()[0] or 0

    conn.close()

    return {
        "total_candidates": total_candidates,
        "data_science": data_science,
        "web_design": web_design,
        "avg_confidence": round(avg_confidence, 2)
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

    cursor.execute("""
        SELECT *
        FROM Candidates
    """)

    rows = cursor.fetchall()

    candidates = []

    for row in rows:

        candidates.append({

            "CandidateID": row[0],
            "FullName": row[1],
            "Email": row[2],
            "Phone": row[3],
            "Education": row[4],
            "Experience": row[5],
            "PredictedCategory": row[6],
            "Confidence": row[7],
            "Skills": row[8],
            "ResumeText": row[9],
            "FileName": row[10],
            "UploadDate": row[11],
            "ResumePath": row[12]

        })

    conn.close()

    return candidates