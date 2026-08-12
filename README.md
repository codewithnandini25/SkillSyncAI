# 🎯 SkillSync AI — Intelligent Career Growth Platform

SkillSync AI is an AI-powered web application that analyzes a candidate's resume against real job role requirements, identifies skill gaps, and recommends personalized learning resources — helping users understand exactly where they stand and how to improve their job readiness.

## ✨ Features

- 📄 **Resume Upload** — Supports PDF and DOCX formats
- 🎯 **Job Role Matching** — Compares resume skills against multiple job roles (Python Developer, Web Developer, Data Analyst, ML Engineer)
- 🔍 **Fuzzy Skill Matching** — Uses fuzzy string matching to accurately detect skills even with spelling/formatting variations
- 📊 **Match Score** — Visual circular progress indicator showing overall compatibility percentage
- ✅ **Matching & Missing Skills** — Clear breakdown of what skills align and what's missing
- 📚 **Personalized Recommendations** — Suggests specific resources to learn missing skills
- 🗄️ **Result History** — All analyses are saved to a MySQL database for future reference
- 🌙 **Dark Mode** — Toggle between light and dark themes
- 🎉 **Interactive UI** — Smooth animations and celebratory confetti on strong match scores

## 🛠️ Tech Stack

**Backend:**
- Python
- Flask (web framework)
- MySQL (database)
- RapidFuzz (fuzzy string matching for skill comparison)
- mysql-connector-python

**Frontend:**
- HTML, CSS, JavaScript
- Jinja2 templating
- Canvas Confetti (celebration animation)

## 🚀 How It Works

1. User uploads their resume (PDF/DOCX) and selects a target job role
2. Backend extracts and parses the resume content
3. Skills are extracted and compared against the required skills for the selected role using fuzzy matching
4. A match percentage is calculated based on how many required skills are found
5. Missing skills are identified, and relevant learning resources are recommended
6. The complete result is saved to the MySQL database
7. Results are displayed with a visual match score, matching skills, missing skills, and recommendations

## 📦 Installation & Setup

1. Clone the repository
```bash
git clone https://github.com/codewithnandini25/SkillSyncAI.git
cd SkillSyncAI
```

2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Set up the MySQL database
```sql
CREATE DATABASE skillsync_ai;
USE skillsync_ai;

CREATE TABLE results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    resume_name VARCHAR(255),
    job_title VARCHAR(255),
    match_percentage FLOAT,
    matching_skills TEXT,
    missing_skills TEXT,
    recommendations TEXT
);
```

5. Update database credentials in `database/db.py` with your own MySQL username and password

6. Run the application
```bash
python app.py
```

7. Open your browser and go to:
8. ## 📌 Future Enhancements

- Integrate NLP-based (spaCy) resume parsing for smarter skill extraction
- Make job roles dynamic via database instead of hardcoded lists
- Add user authentication and personal dashboards
- Deploy live for public access

## 👤 Author

**Nandini**
GitHub: [@codewithnandini25](https://github.com/codewithnandini25)

---

⭐ If you found this project interesting, feel free to star the repo!
