# 🎬 Movie Recommendation System (TF-IDF + Flask)

A **content-based movie recommendation system** built using the **TMDB dataset**, **TF-IDF vectorization**, and **cosine similarity**, deployed as a **Flask web application**.

The system recommends similar movies based on textual features and is robust to **spelling mistakes** using **fuzzy matching**.

---

## 🚀 Features

- Content-based recommendation system
- Uses **TF-IDF + Cosine Similarity**
- Trained on **TMDB 5000 Movies Dataset**
- Handles **misspelled / partial movie names**
- Clean Flask backend
- Simple and responsive HTML UI
- Pre-trained model loaded from `model.pkl`

---

## 🧠 Tech Stack

- **Python**
- **Flask**
- **Scikit-learn**
- **Pandas / NumPy**
- **HTML / CSS**

---

## 📂 Project Structure
```bash
movie-recommendation-system/
│
├── app.py # Flask backend
├── model.pkl # Trained TF-IDF model
├── requirements.txt
├── README.md
│ 
└── templates/
    └── index.html # Frontend UI
```

---

## ⚙️ Model Training Approach

- Dataset: **TMDB 5000 Movies**
- Text Features Used:
  - Movie overview
  - Genres
  - Keywords

## ▶️ How to Run Locally
1. Clone the repository
```bash
git clone https://github.com/RajeshPhulwaria006/movie-recommendation-system.git
cd movie-recommendation-system
```

2. Install dependencies & run
```bash 
pip install -r requirements.txt
python app.py
```
