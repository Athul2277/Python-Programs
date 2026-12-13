
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("reviews.csv").dropna()
model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
model.fit(data["Review"], data["Category"])
review = input("Enter customer review: ")
category = model.predict([review])[0]
print("Predicted review category:", category)
