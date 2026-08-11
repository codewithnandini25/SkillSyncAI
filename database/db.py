import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Nandini@123",
        database="skillsync_ai"
    )


def save_result(resume_name, job_title, match_percentage, matching_skills, missing_skills, recommendations):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO results (resume_name, job_title, match_percentage, matching_skills, missing_skills, recommendations)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        resume_name,
        job_title,
        match_percentage,
        str(matching_skills),
        str(missing_skills),
        str(recommendations),
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


def get_all_results():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM results ORDER BY created_at DESC")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows