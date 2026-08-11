from rapidfuzz import fuzz

JOB_SKILLS = {
    "Python Developer": ["python", "flask", "django", "sql", "git", "github"],
    "Web Developer": ["html", "css", "javascript", "react", "node.js", "git"],
    "Data Analyst": ["python", "sql", "excel", "power bi", "pandas", "numpy", "data analysis"],
    "Machine Learning Engineer": ["python", "machine learning", "nlp", "pandas", "numpy", "sql"],
}

SKILL_RESOURCES = {
    "flask": "Learn Flask",
    "django": "Learn Django",
    "github": "Learn GitHub",
    "react": "Learn React",
    "node.js": "Learn Node.js",
    "aws": "Learn AWS basics",
    "power bi": "Learn Power BI",
    "machine learning": "Learn Machine Learning",
    "nlp": "Learn NLP",
    "mysql": "Learn MySQL",
    "mongodb": "Learn MongoDB",
}


def match_resume_to_job(resume_skills, job_title):

    required_skills = JOB_SKILLS.get(job_title, [])

    matching_skills = []
    missing_skills = []

    for required_skill in required_skills:

        found = False

        for resume_skill in resume_skills:

            score = fuzz.ratio(
                required_skill.lower(),
                resume_skill.lower()
            )

            if score >= 75:
                matching_skills.append(required_skill)
                found = True
                break

        if not found:
            missing_skills.append(required_skill)

    if len(required_skills) > 0:
        match_percentage = round(
            (len(matching_skills) / len(required_skills)) * 100
        )
    else:
        match_percentage = 0

    recommendations = [
        SKILL_RESOURCES.get(skill, f"Learn {skill}")
        for skill in missing_skills
    ]

    return {
        "job_title": job_title,
        "match_percentage": match_percentage,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations,
    }