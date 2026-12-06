"""
utils.py - small helper functions shared by all four notebooks.

Keeping them here means each notebook stays short and readable.
"""
import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Project paths. This file lives in src/, so the project root is its parent's
# parent. Path(...) works the same on Windows, macOS and Linux.
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = PROJECT_ROOT / "data" / "raw" / "IBM_Telco_customer_churn_IBM_dataset.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
CLEAN_CSV_DIR = PROCESSED_DIR / "telco_clean_csv"          # Spark writes a folder of part files
CLEAN_PARQUET_DIR = PROCESSED_DIR / "telco_clean_parquet"
MODEL_DIR = PROJECT_ROOT / "models" / "rf_churn_pipeline"
VIS_DIR = PROJECT_ROOT / "visualizations"
REPORT_DIR = PROJECT_ROOT / "reports"

for _d in (PROCESSED_DIR, VIS_DIR, REPORT_DIR, MODEL_DIR.parent):
    _d.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42


def get_spark(app_name="TelcoChurn"):
    """Create (or reuse) a local SparkSession.

    - master("local[*]") = run Spark on this computer using all CPU cores.
    - PYSPARK_PYTHON makes Spark workers use the SAME Python as the notebook;
      this avoids the most common Windows error ("Python worker failed to connect").
    - shuffle.partitions is lowered from 200 to 8 because our data is small;
      200 tiny partitions would only make everything slower.
    """
    os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
    os.environ.setdefault("PYSPARK_DRIVER_PYTHON", sys.executable)
    from pyspark.sql import SparkSession

    spark = (
        SparkSession.builder.master("local[*]")
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.ui.enabled", "false")
        .config("spark.driver.memory", "2g")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")  # hide very long INFO/WARN messages
    return spark


def to_snake_case(name):
    """'Tenure Months' -> 'tenure_months'. Spark/Parquet dislike spaces in column names."""
    return name.strip().lower().replace(" ", "_")


def safe_write(df, path, fmt):
    """Write a Spark DataFrame to CSV or Parquet.

    On Windows, Spark sometimes cannot write files unless 'winutils.exe' is installed.
    If the normal Spark write fails, we fall back to Pandas for this small
    (7,043-row) cleaned dataset so the project still produces its files.
    Returns "spark" or "pandas-fallback" so the notebook can report what happened.
    """
    path = str(path)
    try:
        writer = df.coalesce(1).write.mode("overwrite")
        if fmt == "csv":
            writer.option("header", True).csv(path)
        else:
            writer.parquet(path)
        return "spark"
    except Exception as err:  # noqa: BLE001 - catch any Java/Hadoop error
        print("Spark write failed, using Pandas fallback. Reason:", str(err)[:200])
        pdf = df.toPandas()
        p = Path(path)
        p.mkdir(parents=True, exist_ok=True)
        if fmt == "csv":
            pdf.to_csv(p / "part-00000.csv", index=False)
        else:
            pdf.to_parquet(p / "part-00000.parquet", index=False)
        return "pandas-fallback"
