import os
from pathlib import Path

from flask import Flask, render_template, send_file

app = Flask(__name__)


@app.route("/")
def index():
    profile = {
        "name": "Suman Dalai",
        "role": "Computer Science Undergraduate",
        "summary": (
            "Computer Science undergraduate with a strong foundation in programming "
            "and core systems subjects. Actively learning Data Structures and "
            "improving problem-solving skills."
        ),
        "location": "Berhampur, Ganjam, Odisha 760002, India",
        "phone": "+91 6372222573",
        "email": "sumandalai145@gmail.com",
        "linkedin": "https://www.linkedin.com/in/suman-dalai-08a740315",
        "github": "https://github.com/Suman-145",
        "education": {
            "degree": "B.Tech in Computer Science and Engineering",
            "institute": "National Institute of Science and Technology, Berhampur",
            "duration": "2024 - 2028",
            "cgpa": "7.68",
        },
        "skills": {
            "Programming Languages": ["C", "C++", "Java", "Python"],
            "Core Subjects": [
                "Data Structures (Currently Learning)",
                "Operating Systems",
                "DBMS",
                "Computer Organization & Architecture",
            ],
            "Tools & Technologies": ["Git", "Linux (WSL)", "MySQL"],
        },
        "certifications": [
            "Workshop: AI & Python (Technical Exposure Session)",
            "Certification: Python Basics - Coursera",
        ],
        "projects": [
            {
                "title": "DSA Learning Tracker",
                "description": (
                    "A structured personal workflow to practice core Data Structures "
                    "problems with progress checkpoints and revision cycles."
                ),
                "stack": "Python, Git",
            },
            {
                "title": "Linux + Git Dev Workflow",
                "description": (
                    "Hands-on development setup in WSL focused on version control, "
                    "branching, and clean commit practices for collaborative coding."
                ),
                "stack": "Linux (WSL), Git, Bash",
            },
            {
                "title": "Python Foundations Practice",
                "description": (
                    "Collection of mini coding exercises to strengthen problem-solving, "
                    "logic building, and implementation speed."
                ),
                "stack": "Python",
            },
        ],
    }
    return render_template("index.html", profile=profile)


@app.route("/resume")
def resume():
    pdf_path = Path(__file__).resolve().parent / "Suman_Dalai_Resume.pdf"
    return send_file(pdf_path, as_attachment=True, download_name="Suman_Dalai_Resume.pdf")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)
