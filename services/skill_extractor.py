SKILLS_DB = [
    "python", "java", "c++", "c", "sql", "html", "css", "javascript",
    "react", "node.js", "flask", "django", "mysql", "mongodb",
    "aws", "git", "github", "machine learning", "nlp",
    "excel", "power bi", "data analysis", "pandas", "numpy"
]


def extract_skills(text):
    text_lower = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if skill in text_lower:
            found_skills.append(skill)

    return found_skills