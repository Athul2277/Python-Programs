import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("purchase_history.csv").dropna()
X = data[["Age", "Previous_Purchases", "Website_Visits"]]
y = data["Purchased"]
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
customer = pd.DataFrame([[25, 4, 12]], columns=X.columns)
prediction = model.predict(customer)[0]
print("Purchase prediction:", "Likely" if prediction else "Unlikely")
