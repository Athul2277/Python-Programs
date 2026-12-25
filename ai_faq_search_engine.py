
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = ["How can I reset my password?", "Where can I track my order?", "How do I request a refund?"]
answers = ["Use the password reset page.", "Visit the order tracking section.", "Submit a refund request through support."]
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(questions)
query = input("Ask a question: ")
scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
best = scores.argmax()
print("Suggested answer:", answers[best] if scores[best] > 0 else "No matching FAQ found")
print("Similarity:", round(scores[best], 2))
