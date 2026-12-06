"""
predict.py - turn raw customer information into a churn prediction.

Usage (inside a notebook or script):
    from predict import load_model, predict_customer
    model, threshold = load_model(spark)
    result = predict_customer(spark, model, threshold, customer_dict)
"""
import json
from pyspark.ml import PipelineModel
from pyspark.sql import types as T

import utils

# Raw input columns the saved pipeline expects (the model does the encoding itself).
CATEGORICAL = [
    "gender", "senior_citizen", "partner", "dependents", "phone_service", "multiple_lines",
    "internet_service", "online_security", "online_backup", "device_protection", "tech_support",
    "streaming_tv", "streaming_movies", "contract", "paperless_billing", "payment_method",
]
NUMERIC = ["tenure_months", "monthly_charges", "total_charges"]

SCHEMA = T.StructType(
    [T.StructField(c, T.StringType(), True) for c in CATEGORICAL]
    + [T.StructField(c, T.DoubleType(), True) for c in NUMERIC]
)


def load_model(spark):
    """Load the saved PipelineModel and the decision threshold chosen in Notebook 4."""
    model = PipelineModel.load(str(utils.MODEL_DIR))
    with open(utils.MODEL_DIR.parent / "decision_threshold.json") as f:
        threshold = json.load(f)["threshold"]
    return model, threshold


def predict_customer(spark, model, threshold, customer):
    """Predict churn for ONE customer given as a dict of raw fields."""
    missing = [c for c in CATEGORICAL + NUMERIC if c not in customer]
    if missing:
        raise ValueError(f"Missing fields: {missing}")
    row = tuple([str(customer[c]) for c in CATEGORICAL] + [float(customer[c]) for c in NUMERIC])
    sdf = spark.createDataFrame([row], schema=SCHEMA)
    out = model.transform(sdf).select("probability").collect()[0]
    p_churn = float(out["probability"][1])      # index 1 = probability of class "churn"
    return {
        "churn_probability": round(p_churn, 4),
        "prediction": "WILL LIKELY CHURN" if p_churn >= threshold else "LIKELY TO STAY",
        "threshold_used": threshold,
    }
