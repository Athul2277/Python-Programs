
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("candidate_resumes.csv").dropna(subset=["Resume_Text"])
job = input("Enter job requirements: ")
vectorizer = TfidfVectorizer(stop_words="english")
vectors = vectorizer.fit_transform([job] + data["Resume_Text"].tolist())
data["Match_Score"] = cosine_similarity(vectors[0:1], vectors[1:]).flatten() * 100
print(data.sort_values("Match_Score", ascending=False)[["Candidate", "Match_Score"]])
