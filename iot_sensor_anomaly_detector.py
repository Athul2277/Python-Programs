
import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("sensor_readings.csv")
features = data[["Temperature", "Pressure", "Humidity"]].dropna()
detector = IsolationForest(contamination=0.03, random_state=42)
data.loc[features.index, "Status"] = detector.fit_predict(features)
data["Status"] = data["Status"].map({1: "Normal", -1: "Anomaly"})
print(data[data["Status"] == "Anomaly"])
data.to_csv("sensor_anomaly_report.csv", index=False)
