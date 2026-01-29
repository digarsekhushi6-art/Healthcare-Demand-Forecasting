import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_absolute_percentage_error
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/daily_utilization.csv")
df["date"] = pd.to_datetime(df["date"])

prophet_df = df[["date", "visits"]]
prophet_df.columns = ["ds", "y"]

train = prophet_df[:-30]
test = prophet_df[-30:]

model = Prophet()
model.fit(train)

future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)

predicted = forecast.tail(30)["yhat"].values
actual = test["y"].values

mape = mean_absolute_percentage_error(actual, predicted)
accuracy = round((1 - mape) * 100, 2)

print(f"📈 Forecast Accuracy (last 30 days): {accuracy}%")

forecast[["ds", "yhat"]].to_csv("data/processed/forecast_results.csv", index=False)
print("✅ Forecast results saved: data/processed/forecast_results.csv")

model.plot(forecast)
plt.title("Healthcare Demand Forecast (Visits)")
plt.show()
