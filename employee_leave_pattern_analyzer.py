
import pandas as pd

data = pd.read_csv("employee_leaves.csv")
data["Leave_Date"] = pd.to_datetime(data["Leave_Date"])
data["Weekday"] = data["Leave_Date"].dt.day_name()
report = data.groupby("Weekday").size().sort_values(ascending=False)
print("Leave distribution by weekday:")
print(report)
report.to_csv("leave_pattern_report.csv")
