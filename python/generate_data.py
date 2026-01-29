import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2022-01-01", end="2024-12-31", freq="D")
locations = ["New York", "Chicago", "Dallas", "San Francisco"]
services = ["Primary Care", "Pharmacy", "Emergency"]

data = []

for date in dates:
    for loc in locations:
        for service in services:
            base = {
                "Primary Care": 60,
                "Pharmacy": 90,
                "Emergency": 40
            }[service]

            seasonal = 10 * np.sin(2 * np.pi * date.dayofyear / 365)
            noise = np.random.normal(0, 5)

            visits = max(0, int(base + seasonal + noise))

            data.append([
                date, loc, service,
                visits,
                int(visits * 0.8),
                int(visits * 0.6)
            ])

df = pd.DataFrame(
    data,
    columns=[
        "date",
        "location",
        "service",
        "visits",
        "appointments",
        "prescriptions"
    ]
)

df.to_csv("data/raw/healthcare_utilization.csv", index=False)
print("✅ Synthetic healthcare data generated: data/raw/healthcare_utilization.csv")
