from flask import Flask, render_template, request, send_file
import random

app = Flask(__name__)

learning_links = {
    "Python": "https://www.w3schools.com/python/",
    "Machine Learning": "https://www.coursera.org/learn/machine-learning",
    "Deep Learning": "https://www.deeplearning.ai/",
    "SQL": "https://www.w3schools.com/sql/",
    "HTML": "https://www.w3schools.com/html/",
    "CSS": "https://www.w3schools.com/css/",
    "JavaScript": "https://www.w3schools.com/js/",
    "React": "https://react.dev/learn"
}

career_data = {
    "Data Scientist": {
        "gaps": ["Machine Learning", "SQL", "Python"],
        "roadmap": ["Learn Python", "Learn Data Analysis", "Learn ML", "Build Projects"],
        "projects": ["Sales Prediction Model", "Customer Segmentation"],
        "advice": "Focus on data, ML algorithms and real datasets."
    },
    "Web Developer": {
        "gaps": ["HTML", "CSS", "JavaScript", "React"],
        "roadmap": ["Learn HTML & CSS", "Learn JavaScript", "Learn React", "Build Portfolio"],
        "projects": ["Portfolio Website", "Blog Website"],
        "advice": "Build beautiful and responsive websites."
    },
    "AI Engineer": {
        "gaps": ["Python", "Machine Learning", "Deep Learning"],
        "roadmap": ["Learn Python", "Learn ML", "Learn Deep Learning", "Deploy Models"],
        "projects": ["Image Classifier", "Chatbot"],
        "advice": "Master AI models and neural networks."
    }
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    username = request.form.get("username", "User")
    interest = request.form.get("interest", "").lower()
    resume_text = request.form.get("resume_text", "").lower()

    if "data" in interest:
        career = "Data Scientist"
    elif "web" in interest:
        career = "Web Developer"
    else:
        career = "AI Engineer"

    careers = [
        (career, random.randint(70, 95)),
        ("Web Developer", random.randint(50, 70)),
        ("Data Scientist", random.randint(50, 70))
    ]

    readiness = random.randint(40, 85)
    resume_strength = random.randint(30, 80)

    resume_skills = [skill for skill in ["python", "ml", "sql", "html", "css"] if skill in resume_text]

    data = career_data[career]

    return render_template("result.html",
                           username=username,
                           careers=careers,
                           readiness=readiness,
                           resume_strength=resume_strength,
                           resume_skills=resume_skills,
                           gaps=data["gaps"],
                           roadmap=data["roadmap"],
                           projects=data["projects"],
                           advice=data["advice"],
                           learning_links=learning_links)

@app.route("/download_report")
def download_report():
    with open("career_report.txt", "w") as f:
        f.write("Career Report Generated Successfully!")
    return send_file("career_report.txt", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
