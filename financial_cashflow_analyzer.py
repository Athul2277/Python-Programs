
import pandas as pd

data = pd.read_csv("cashflow.csv")
data["Date"] = pd.to_datetime(data["Date"])
data["Net_Cashflow"] = data["Income"] - data["Expenses"]
monthly = data.groupby(data["Date"].dt.to_period("M"))["Net_Cashflow"].sum()
print("Monthly cashflow:")
print(monthly)
print("Total net cashflow:", round(data["Net_Cashflow"].sum(), 2))
monthly.to_csv("monthly_cashflow_report.csv")
