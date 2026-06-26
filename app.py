from flask import Flask, render_template, request, jsonify
from recommender import TechStackRecommender

app = Flask(__name__)

recommender = TechStackRecommender()

available_skills = [
    "Python", "Machine Learning", "Deep Learning", "SQL", "Pandas",
    "NumPy", "HTML", "CSS", "JavaScript", "React", "Flask",
    "Django", "Git", "Docker", "Kubernetes", "AWS", "Cloud",
    "Linux", "Power BI", "Tableau", "Excel", "Cyber Security",
    "API", "Database", "Automation"
]


@app.route("/")
def home():
    return render_template("index.html", skills=available_skills)


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    selected_skills = data.get("skills", [])

    if len(selected_skills) < 3:
        return jsonify({
            "success": False,
            "message": "Please select at least 3 skills."
        })

    recommendations = recommender.recommend(selected_skills, top_n=3)

    return jsonify({
        "success": True,
        "recommendations": recommendations
    })


if __name__ == "__main__":
    app.run(debug=True)