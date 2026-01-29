CREATE TABLE dim_date (
    date_id INT,
    date DATE,
    year INT,
    month INT,
    day INT
);

CREATE TABLE dim_location (
    location_id INT,
    location_name VARCHAR(50)
);

CREATE TABLE dim_service (
    service_id INT,
    service_name VARCHAR(50)
);

CREATE TABLE fact_utilization (
    date_id INT,
    location_id INT,
    service_id INT,
    visits INT,
    appointments INT,
    prescriptions INT
);
