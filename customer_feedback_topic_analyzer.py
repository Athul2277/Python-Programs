import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

data = pd.read_csv("customer_feedback.csv").dropna(subset=["Feedback"])
vectorizer = CountVectorizer(stop_words="english", max_features=10)
matrix = vectorizer.fit_transform(data["Feedback"])
frequencies = matrix.sum(axis=0).A1
topics = sorted(zip(vectorizer.get_feature_names_out(), frequencies), key=lambda x: x[1], reverse=True)
for word, count in topics:
    print(word, ":", count)
