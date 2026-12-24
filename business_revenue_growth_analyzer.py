
import pandas as pd

data = pd.read_csv("monthly_revenue.csv")
data["Month"] = pd.to_datetime(data["Month"])
data = data.sort_values("Month")
data["Growth_Percentage"] = data["Revenue"].pct_change() * 100
print(data[["Month", "Revenue", "Growth_Percentage"]].round(2))
data.to_csv("revenue_growth_report.csv", index=False)
