
import pandas as pd

data = pd.read_csv("customer_data.csv")
rules = {
    "Customer_ID": data["Customer_ID"].notna(),
    "Email": data["Email"].str.contains(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", na=False),
    "Age": data["Age"].between(18, 100),
    "Phone": data["Phone"].astype(str).str.fullmatch(r"\d{10}", na=False)
}
for field, valid in rules.items():
    print(field, "Invalid records:", int((~valid).sum()))
data["Valid_Record"] = pd.DataFrame(rules).all(axis=1)
data.to_csv("validated_customer_data.csv", index=False)
