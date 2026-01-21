from flask import Flask, render_template, request
import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    data = pickle.load(f)

tfidf_matrix = data["tfidf_matrix"]
movie_titles = data["movie_titles"]

def recommend(movie_name, top_n=5):
    if movie_name not in movie_titles:
        return []

    idx = movie_titles.index(movie_name)

    similarity_scores = cosine_similarity(
        tfidf_matrix[idx], tfidf_matrix
    ).flatten()

    similar_indices = similarity_scores.argsort()[::-1][1:top_n+1]

    return [movie_titles[i] for i in similar_indices]

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    selected_movie = ""

    if request.method == "POST":
        selected_movie = request.form.get("movie")
        recommendations = recommend(selected_movie)

    return render_template(
        "index.html",
        movies=movie_titles,
        recommendations=recommendations,
        selected_movie=selected_movie
    )

if __name__ == "__main__":
    app.run(debug=True)
