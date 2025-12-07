import pickle
from google.cloud import bigquery
import pandas as pd

client = bigquery.Client()

#load model
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

#load data
df = client.query("""
SELECT *
FROM `predictive-maintenance-478418.ml.training_dataset`
""").to_dataframe()

features  = ["Rotational speed _rpm_","Air temperature _K_","Process temperature _K_", "Torque _Nm_","Tool wear _min_"]
X = df[features]

df["failure_prediction"] = model.predict(X)

#write results
table_id = "predictive-maintenance-478418.analytics.failure_predictions"

job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")

job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
job.result()  

