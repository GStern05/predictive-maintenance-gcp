# predictive-maintenance-gcp
# Predictive Maintenance Pipeline (End-to-End Cloud Project)

## Overview

This project demonstrates an end-to-end predictive maintenance workflow using BigQuery, Python and Power BI, including automated data pipelines, supervised machine learning, and anomaly detection. It is designed as a real-world simulation similar to industrial IoT monitoring systems.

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
Python model training and detecting anomalies
|
Batch inference (scheduled)
|
v
Predictions stored back in BigQuery
|
Power BI dashboard for insights
---


## Machine Learning

This project includes two predictive components that operate on machine sensor readings. Both models are trained in Python using data loaded directly from BigQuery, and predictions are written back into BigQuery for use in the dashboard.

---

### 🔹 Machine Failure Prediction (Supervised)

A **Random Forest classifier** predicts whether a machine is likely to fail based on current sensor behaviour.

**Details**
- binary classification (failure vs normal)
- trained using `ml.training_dataset` from BigQuery
- features:air temperature, process temperature, torque, rotational speed, tool wear
- trained in Python (scikit-learn)
- predictions stored back into BigQuery
- model saved as `model.pkl`

**Purpose**
> Estimate failure probability from live sensor data so maintenance can be scheduled proactively instead of reactively.

---

### 🔹 Anomaly Detection (Unsupervised)

An **Isolation Forest** model identifies unusual operating conditions based solely on sensor patterns.

**Details**
- unsupervised learning
- uses only sensor telemetry (no labels needed)
- produces anomaly score + anomaly flag
- anomaly output table written to BigQuery
- model saved as `anomaly_model.pkl`

**Purpose**
> Detect early abnormal behaviour even before recorded failure events exist.

---

### 📐 ML in the Pipeline
---

## MLOps Component

- BigQuery scheduled queries automate continuous data transformation  
- Batch inference pipeline generates updated predictions  
- Output stored in prediction tables for downstream analysis  

---

## Dashboard

A Google Lookr dashboard visualizes:

- High Priority Machines 
- Current anomalous machines
- Machines by priority level
- Distribution of at-risk machines 
https://lookerstudio.google.com/u/0/reporting/f86168c8-8ec2-4e6e-957b-16b976bc30ca/page/9Z8nF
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
| BigQuery ingestion | Completed |
| Data cleaning and SQL feature engineering | Completed |
| Machine learning model training | Completed |
| Batch inference pipeline | Completed |

| Dashboard | Completed  |
| Documentation | In progress |

---

## Contact

For questions or collaboration, feel free to reach out.
