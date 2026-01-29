import pandas as pd

df = pd.read_csv("data/raw/healthcare_utilization.csv")
df["date"] = pd.to_datetime(df["date"])

daily = (
    df.groupby("date")[["visits", "appointments", "prescriptions"]]
    .sum()
    .reset_index()
)

daily.to_csv("data/processed/daily_utilization.csv", index=False)
print("✅ Daily utilization dataset saved: data/processed/daily_utilization.csv")
