-- Monthly utilization trend
SELECT
    year,
    month,
    SUM(visits) AS total_visits
FROM fact_utilization f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY year, month
ORDER BY year, month;

-- Service-wise demand
SELECT
    s.service_name,
    SUM(f.visits) AS total_visits
FROM fact_utilization f
JOIN dim_service s ON f.service_id = s.service_id
GROUP BY s.service_name;

-- Peak demand days
SELECT
    d.date,
    SUM(f.visits) AS daily_visits
FROM fact_utilization f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.date
ORDER BY daily_visits DESC;
