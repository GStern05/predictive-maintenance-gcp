# predictive-maintenance-gcp
# Predictive Maintenance Pipeline (End-to-End Cloud Project)

## Overview

This project simulates a real-world predictive maintenance system using industrial IoT sensor data. The original AI4I Predictive Maintenance dataset has been restructured into separate raw data tables and modified with timestamps, missing values, duplicates, and anomalies to reflect realistic data quality conditions.

The workflow includes cloud storage, SQL-based data transformation, feature engineering, machine learning model training, scheduled batch inference, and operational reporting using Power BI. The project demonstrates cloud, SQL, data engineering, machine learning, and basic MLOps practices similar to systems used for monitoring industrial or self-service device fleets.

---

## Architecture

Raw Data (CSV Files in Google Cloud Storage)
|
v
BigQuery (RAW tables)
|
SQL cleaning and joins
|
v
Clean and structured datasets
|
SQL-based feature engineering
|
v
Machine learning feature store
|
Python model training and evaluation
|
Batch inference (scheduled)
|
v
Predictions stored back in BigQuery
|
Power BI dashboard for insights

yaml
Copy code

---

## Repository Structure

project/
│
├─ data/
│ ├─ raw/
│ ├─ processed/
│ └─ feature_store/
│
├─ sql/
│ ├─ 01_raw_import.sql
│ ├─ 02_data_cleaning.sql
│ ├─ 03_feature_engineering.sql
│ └─ 04_scheduled_predictions.sql
│
├─ notebooks/
│ ├─ exploratory_analysis.ipynb
│ ├─ model_training.ipynb
│ └─ batch_inference.ipynb
│
├─ scripts/
│ ├─ generate_raw_tables.py
│ └─ upload_to_gcp.py
│
└─ dashboards/
└─ powerbi_report.pbix

yaml
Copy code

---

## Data Model

The original dataset was split into the following simulated domain tables:

| Table Name | Description |
|-----------|-------------|
| `machine_metadata` | Static information about machines and product types |
| `sensor_logs` | Time-series sensor measurements with simulated irregular timestamps, noise, and missing values |
| `production_logs` | Operational context such as torque and tool wear |
| `maintenance_logs` | Failure records and maintenance history |

---

## Machine Learning

A supervised machine learning model is trained to predict equipment failure based on engineered features such as lag metrics and rolling averages generated in SQL.

The modelling process includes:

- Exploratory analysis  
- Time-aware train/validation split  
- Baseline and advanced models (Logistic Regression, Random Forest, XGBoost)  
- Imbalanced classification evaluation metrics  

---

## MLOps Component

- BigQuery scheduled queries automate continuous data transformation  
- Batch inference pipeline generates updated predictions  
- Output stored in prediction tables for downstream analysis  

---

## Dashboard

A Power BI dashboard visualizes:

- Machine failure probability over time  
- High-risk equipment  
- Feature importance  
- Suggested maintenance prioritization  

---

## Skills Demonstrated

- SQL (joins, window functions, feature engineering, CTEs, data cleaning)  
- Google Cloud Platform (Cloud Storage, BigQuery, scheduled queries)  
- Python (pandas, scikit-learn, modelling and inference pipeline)  
- Data engineering and MLOps foundations  
- Power BI reporting and insight communication  

---

## Project Status

| Component | Status |
|----------|--------|
| Dataset restructuring | Completed |
| BigQuery ingestion | In progress |
| Data cleaning and SQL feature engineering | Pending |
| Machine learning model training | Pending |
| Batch inference pipeline | Pending |
| Dashboard | Pending |
| Documentation | In progress |

---

## Contact

For questions or collaboration, feel free to reach out.
