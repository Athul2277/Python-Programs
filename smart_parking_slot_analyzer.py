
import pandas as pd

data = pd.read_csv("parking_records.csv")
data["Entry_Time"] = pd.to_datetime(data["Entry_Time"])
data["Exit_Time"] = pd.to_datetime(data["Exit_Time"])
data["Duration_Hours"] = (data["Exit_Time"] - data["Entry_Time"]).dt.total_seconds() / 3600
occupancy = data.groupby("Slot_ID")["Duration_Hours"].sum()
print("Parking usage by slot:")
print(occupancy.sort_values(ascending=False))
occupancy.to_csv("parking_usage_report.csv")
