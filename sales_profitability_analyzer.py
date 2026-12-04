
import pandas as pd

data = pd.read_csv("sales_data.csv")
data["Revenue"] = data["Quantity"] * data["Selling_Price"]
data["Cost"] = data["Quantity"] * data["Cost_Price"]
data["Profit"] = data["Revenue"] - data["Cost"]
report = data.groupby("Product")["Profit"].sum().sort_values(ascending=False)
print("Most profitable products:")
print(report.head(10))
report.to_csv("product_profitability.csv")
