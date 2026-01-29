# Healthcare Utilization & Demand Forecasting Platform

## Business Problem
Healthcare organizations struggle to predict patient demand, leading to overstaffing or service shortages.

## Solution
This project builds an end-to-end analytics workflow:
- Generate healthcare utilization data (synthetic)
- Prepare daily utilization dataset
- Forecast demand using Prophet
- Export results for BI dashboards

## Tech Stack
- Python (Pandas, Prophet, scikit-learn, matplotlib)
- SQL (star schema design + analytics queries)
- Power BI / Tableau (dashboard layer)

## How to Run
1) Install dependencies  
`pip install -r requirements.txt`

2) Generate data  
`python python/generate_data.py`

3) Prepare daily dataset  
`python python/data_preparation.py`

4) Run forecasting  
`python python/forecasting_prophet.py`

Outputs:
- `data/raw/healthcare_utilization.csv`
- `data/processed/daily_utilization.csv`
- `data/processed/forecast_results.csv`

## KPI
Forecast Accuracy is printed in the terminal using MAPE on the last 30 days.
