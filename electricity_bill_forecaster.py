
import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("electricity_history.csv")
data["Month_Number"] = range(1, len(data) + 1)
X = data[["Month_Number"]]
y = data["Bill_Amount"]
model = LinearRegression()
model.fit(X, y)
next_month = pd.DataFrame({"Month_Number": [len(data) + 1]})
forecast = model.predict(next_month)[0]
print("Estimated next electricity bill:", round(forecast, 2))
