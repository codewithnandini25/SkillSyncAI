from rapidfuzz import fuzz


def match_skills(resume_skills, required_skills):
    matched_skills = []
    missing_skills = []

    for required in required_skills:
        best_score = 0
        best_match = None

        for resume in resume_skills:
            score = fuzz.ratio(
                required.lower(),
                resume.lower()
            )

            if score > best_score:
                best_score = score
                best_match = resume

        if best_score >= 75:
            matched_skills.append({
                "required": required,
                "matched": best_match,
                "score": best_score
            })
        else:
            missing_skills.append(required)

    total_skills = len(required_skills)

    if total_skills > 0:
        match_percentage = round(
            (len(matched_skills) / total_skills) * 100
        )
    else:
        match_percentage = 0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }