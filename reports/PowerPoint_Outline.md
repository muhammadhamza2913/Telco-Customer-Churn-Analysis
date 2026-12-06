# PowerPoint Outline (12 slides, about 10-12 minutes)

**Slide 1 - Title.** Telco Customer Churn Analysis Using Spark, Spark SQL, Matplotlib, Seaborn and Machine Learning. Muhammad Hamza, AI & Data Science.

**Slide 2 - Problem and motivation.** Losing customers costs revenue; about 1 in 4 customers in this dataset churned (26.5%). Goal: understand patterns and predict who may leave.

**Slide 3 - Dataset.** IBM Telco Customer Churn: 7,043 customers, 33 columns (customer profile, services, account, location, churn fields). Target: churn Yes/No. Note: several columns are leakage (churn_score, cltv, churn_reason).

**Slide 4 - Tools and architecture.** Diagram: CSV -> PySpark cleaning -> Parquet -> Spark SQL analysis -> Pandas (aggregates only) -> Matplotlib/Seaborn charts; Parquet -> Spark MLlib pipeline -> saved model -> predictions.

**Slide 5 - Data cleaning.** 7,043 rows, 0 duplicates; 11 blank `total_charges` (all tenure 0, set to 0); dropped constant columns; no IQR outliers; saved CSV + Parquet.

**Slide 6 - Spark SQL findings (1).** Contract: month-to-month 42.7% / one-year 11.3% / two-year 2.8%. Tenure: 47.4% churn in first 12 months vs 9.5% after 48 months. (Use charts 04 and 07.)

**Slide 7 - Spark SQL findings (2).** Electronic check 45.3% vs 15-19% others; fiber optic 41.9% vs DSL 19.0%; seniors 41.7% vs 23.6%; gender: no meaningful difference. (Charts 03, 05, 06, 10.)

**Slide 8 - More insights.** Neither tech support nor online security: 49.0% churn vs 9.0% with both; high-risk combination (month-to-month + fiber + e-check) 60.4%. Top stated reasons: competitors, staff attitude. (Charts 11-13.)

**Slide 9 - Machine learning approach.** Pipeline: StringIndexer -> OneHotEncoder -> VectorAssembler -> Random Forest; 70/15/15 split; class weights; leakage columns removed; settings and threshold chosen on validation set.

**Slide 10 - Model results.** Test: ROC-AUC 0.859, accuracy 79.8% (baseline 71.8%), churn-class precision 62.0%, recall 73.4%, F1 0.672 at threshold 0.55. Show confusion matrix (chart 15).

**Slide 11 - What drives predictions and how it is used.** Feature importance (chart 16): contract type, tenure, total charges, online security, tech support. Risk tiers on test set: Low 6.5%, Medium 30.2%, High 67.5% actual churn. Live prediction demo with `predict_customer`.

**Slide 12 - Recommendations, limitations, conclusion.** Test retention offers on High-risk customers; promote longer contracts and first-year onboarding; trial support/security bundles; review fiber offer and support quality. Limitations: association not causation, one snapshot, small test set, sample dataset. Thank you / questions.
