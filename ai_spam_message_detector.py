
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = ["Win a free prize now", "Meeting scheduled for tomorrow", "Claim your reward immediately", "Please send the project report"]
labels = ["spam", "normal", "spam", "normal"]
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)
model = MultinomialNB()
model.fit(X, labels)
message = input("Enter a message: ")
prediction = model.predict(vectorizer.transform([message]))[0]
print("Message classification:", prediction)
