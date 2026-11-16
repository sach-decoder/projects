# Bank Customer Churn Prediction

Built a customer-churn prediction prototype to help a bank identify customers who may leave and prioritize retention outreach. The project combines exploratory analysis, machine learning, a prediction API, data persistence, and a Power BI dashboard.

## What I built

- Explored 10,000 customer records and examined churn patterns across customer attributes.
- Trained an XGBoost binary classifier to estimate churn probability.
- Addressed the imbalanced target with SMOTE on the training data, and used a stratified 75/25 train-test split.
- Saved the trained model and preprocessing artifacts; generated churn probabilities for the customer dataset.
- Created a Flask prediction endpoint with a PostgreSQL persistence path, plus a Power BI dashboard.

## Results

- **Churn rate:** 20.37% (2,037 of 10,000 customers).
- **Test accuracy:** 82.32% on 2,500 held-out records.
- **Churn-class performance:** 64% recall, 56% precision, and 0.60 F1. This highlights the trade-off between finding more at-risk customers and generating false alerts.
- **Model feature importance:** `active_member` ranked highest by gain in the notebook's analysis.

The main modeling challenge was the minority churn class. SMOTE balanced the training labels (5,972 records per class); the test set retained the original class distribution. The results are an initial benchmark, not evidence of production performance.

## Methods and tools

Python, pandas, NumPy, scikit-learn, imbalanced-learn (SMOTE), XGBoost, Flask, PostgreSQL, and Power BI. Preprocessing included categorical encoding and MinMax scaling of balance and estimated salary; evaluation used accuracy and per-class precision, recall, and F1.
