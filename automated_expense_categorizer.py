import pandas as pd

data = pd.read_csv("expenses.csv")
categories = {
    "Food": ["restaurant", "grocery", "cafe"],
    "Travel": ["taxi", "flight", "hotel"],
    "Shopping": ["clothing", "electronics", "store"],
    "Utilities": ["electricity", "internet", "water"]
}
def categorize(description):
    text = str(description).lower()
    return next((category for category, words in categories.items()
                 if any(word in text for word in words)), "Other")
data["Category"] = data["Description"].apply(categorize)
print(data.groupby("Category")["Amount"].sum())
data.to_csv("categorized_expenses.csv", index=False)
