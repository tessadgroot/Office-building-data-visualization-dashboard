# Office Building Data ETL Pipeline (Python)

## 📌 Project Overview
This project is a Python-based ETL (Extract, Transform, Load) pipeline that processes environmental sensor data from an office building. It reads raw CSV sensor files, validates and cleans the data, removes outliers, performs simple aggregations, and stores the processed results in a SQLite database.

The goal of this project is to demonstrate:
- ETL pipeline design (Extract → Transform → Load)
- Working with CSV and time-series data
- Data validation and outlier detection
- Resampling and aggregation of time-series measurements
- SQLite database integration
- Logging and basic error handling
- Writing modular and maintainable Python code

This project was built as part of a structured learning path toward a data engineering / software engineering role.

## 🧱 Project Architecture

    office-building-data-visualization-dashboard/    
    ├── src/
    │   ├── reader/
    │   │   └── reader.py          # Reads CSV files and resamples data
    │   ├── transform/
    │   │   ├── outliers.py        # Detects and removes outliers
    │   │   └── aggregation.py     # Performs min/max aggregation calculations
    │   └── load/
    │       └── load.py            # Loads processed data into a SQLite database
    ├── data/
    │   ├── raw/                   # Raw sensor CSV files (temperature, humidity, CO2, etc.)
    │   │   └── 415/               # Example room folder
    │   └── processed/             # SQLite database stored here
    ├── main.py                     # Pipeline orchestration
    └── README.md

## ⚙️ Features

✔ Reads raw sensor CSV files (temperature, humidity, CO2, light, PIR) and resamples data to 1-minute intervals

✔ Cleans and validates data:
- Converts timestamps from Unix to datetime
- Filters out missing or NaN values
- Removes outliers using the Interquartile Range (IQR) method for temperature, humidity, and CO2

✔ Performs basic aggregation:
- Calculates average of 5 highest and 5 lowest measurements for temperature, humidity, and CO2

✔ Loads cleaned data into a SQLite database:
- Automatic table creation if it doesn’t exist
- Avoids duplicate rows based on timestamp
- Stores database in data/processed/office_building_data.db

✔ Logs key pipeline steps and decisions:
- Number of outliers removed
- Number of rows inserted into the database

✔ Modular ETL structure with clear separation of responsibilities: Reader → Transform → Aggregation → Load

## 📊 Dataset Description

The dataset consists of sensor measurements from an office building, including:
- Timestamped observations
- Temperature (°C)
- Humidity (%)
- CO2 (ppm)
- Light intensity (lux)
- PIR motion detection (binary)

The data represents real-world time-series measurements and may include missing values or extreme readings, which are handled during the transform phase.

## 🧠 What This Project Demonstrates

This project demonstrates the ability to:
- Design and implement a complete ETL pipeline for time-series sensor data
- Apply data validation and outlier filtering using domain rules
- Aggregate measurements for summary statistics
- Persist processed data into a relational database (SQLite)
- Write clean, modular, and maintainable Python code
- Use logging to monitor and debug data processing steps