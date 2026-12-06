
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("employee_productivity.csv")
features = data[["Tasks_Completed", "Hours_Worked", "Projects_Handled"]].dropna()
scaled = StandardScaler().fit_transform(features)
model = KMeans(n_clusters=3, random_state=42, n_init=10)
data.loc[features.index, "Productivity_Group"] = model.fit_predict(scaled)
data.to_csv("productivity_groups.csv", index=False)
print(data["Productivity_Group"].value_counts())
