# Telco Customer Churn Analysis Using Apache Spark, Spark SQL, Matplotlib, Seaborn and Machine Learning

**Student:** Muhammad Hamza  |  **Course:** Artificial Intelligence & Data Science
**Type:** Big Data Analytics, Data Visualization and Machine Learning
**Dataset:** IBM Telco Customer Churn (7,043 customers; this IBM version has **33 columns**, not the 21 of the Kaggle "blastchar" version)

## What the project does
1. Loads and cleans the real dataset with **PySpark**.
2. Explores churn with **Spark SQL** (churn *rates* inside every customer group).
3. Draws 13 charts with **Matplotlib + Seaborn** (only small aggregated tables are converted to Pandas).
4. Trains a **Random Forest** with **Spark MLlib** (class weights, leakage removed, preprocessing fitted on training data only).
5. Predicts churn probability for a customer and gives business recommendations.

## Folder structure
```
Telco_Customer_Churn_Project/
|-- data/
|   |-- raw/                 original IBM CSV (never modified)
|   `-- processed/           cleaned data: telco_clean_csv/ and telco_clean_parquet/
|-- notebooks/
|   |-- 01_data_loading_and_cleaning.ipynb
|   |-- 02_exploratory_data_analysis.ipynb
|   |-- 03_data_visualization.ipynb
|   `-- 04_random_forest_model.ipynb
|-- models/                  rf_churn_pipeline/ (saved Spark PipelineModel) + decision_threshold.json
|-- visualizations/          16 PNG charts
|-- reports/                 report, PPT outline, setup guide, evaluation + prediction files
|-- src/                     utils.py, predict.py, run_all.py
|-- README.md
`-- requirements.txt
```

## How to run
1. Install Java (8/11/17/21) and Python, then `pip install -r requirements.txt` (full Windows guide: `reports/Setup_Guide.md`).
2. Open `notebooks/` in Jupyter and run notebooks **01 -> 04** in order (Restart & Run All), **or** run `python src/run_all.py`.
3. Tested with Python 3.12, Java 21, PySpark 3.5.3. The whole pipeline takes a few minutes on a laptop.

## Predict for a new customer
```python
import sys; sys.path.append("src")
import utils, predict
spark = utils.get_spark()
model, threshold = predict.load_model(spark)
print(predict.predict_customer(spark, model, threshold, {...19 raw fields...}))
```
See Notebook 04 for a complete example.

## Important design decisions
- **Leakage removed:** `churn_score`, `cltv`, `churn_reason`, `churn`/`churn_value` are never model inputs.
- **No leakage through preprocessing:** the Spark `Pipeline` fits encoders only on the training set.
- **Honest evaluation:** 70/15/15 train/validation/test split. Settings and the decision threshold are chosen on the validation set; the test set is used once.
- **Class imbalance:** class weights computed from the training set.
- **Association is not causation:** findings describe patterns, not causes.

## Main output files
| File | Content |
|---|---|
| `data/processed/telco_clean_csv/`, `telco_clean_parquet/` | Cleaned dataset |
| `visualizations/*.png` | Charts 01-13 (EDA) and 14-16 (model) |
| `models/rf_churn_pipeline/` | Trained pipeline (indexers, encoder, assembler, Random Forest) |
| `reports/model_evaluation.json` / `model_evaluation_summary.csv` | Accuracy, precision, recall, F1, ROC-AUC, confusion counts |
| `reports/churn_predictions_test_set.csv` | Predicted probability and risk tier for every test-set customer |
| `reports/example_predictions.csv` | Example predictions for real held-out customers |
| `reports/feature_importance.csv`, `hyperparameter_search.csv` | Model diagnostics |
| `reports/Telco_Churn_Project_Report.docx` | University-style project report |
| `reports/PowerPoint_Outline.md` | Slide-by-slide presentation outline |
