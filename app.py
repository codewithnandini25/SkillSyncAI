from flask import Flask, render_template, request
import os
from services.resume_parser import extract_resume_text
from services.skill_extractor import extract_skills
from services.matcher import match_resume_to_job
from database.db import save_result , get_all_results

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["GET", "POST"])
def analyze():

    if request.method == "POST":
        resume = request.files.get("resume")

        if resume:
            upload_folder = "uploads"
            os.makedirs(upload_folder, exist_ok=True)

            file_path = os.path.join(upload_folder, resume.filename)
            resume.save(file_path)

            resume_text = extract_resume_text(file_path)
            skills_found = extract_skills(resume_text)

            job_title = request.form.get("job_title")
            result = match_resume_to_job(skills_found, job_title)

            save_result(
                resume.filename,
                result["job_title"],
                result["match_percentage"],
                result["matching_skills"],
                result["missing_skills"],
                result["recommendations"]
            )

            return render_template("result.html", result=result)

    return render_template("analyze.html")

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/history")
def history():
    results = get_all_results()
    return render_template("history.html", results=results)


@app.route("/dashboard")
def dashboard():
    results = get_all_results()

    total_resumes = len(results)

    if results:
        average_match = sum(float(r["match_percentage"]) for r in results) / total_resumes
        highest_match = max(float(r["match_percentage"]) for r in results)
        recent_results = results[:5]
    else:
        average_match = 0
        highest_match = 0
        recent_results = []

    return render_template(
        "dashboard.html",
        total_resumes=total_resumes,
        average_match=round(average_match, 1),
        highest_match=highest_match,
        recent_results=recent_results
    )


if __name__ == "__main__":
    app.run(debug=True)