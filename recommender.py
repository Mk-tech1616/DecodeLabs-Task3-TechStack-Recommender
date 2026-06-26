import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TechStackRecommender:
    def __init__(self, csv_path="raw_skills.csv"):
        self.data = pd.read_csv(csv_path)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.skill_matrix = self.vectorizer.fit_transform(self.data["skills"])

    def recommend(self, user_skills, top_n=3):
        user_text = " ".join(user_skills)
        user_vector = self.vectorizer.transform([user_text])

        similarity_scores = cosine_similarity(user_vector, self.skill_matrix).flatten()

        self.data["score"] = similarity_scores
        results = self.data.sort_values(by="score", ascending=False).head(top_n)

        recommendations = []

        for _, row in results.iterrows():
            recommendations.append({
                "role": row["role"],
                "category": row["category"],
                "description": row["description"],
                "skills": row["skills"].split(),
                "score": round(row["score"] * 100, 2)
            })

        return recommendations