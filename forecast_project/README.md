# Retail Demand Forecasting

## Project

Built a notebook-based demand-forecasting study to help retailers anticipate product demand and make better inventory and replenishment decisions. The analysis uses 73,100 records covering five stores, 100 products, and 15 inventory, sales, pricing, promotion, weather, and seasonal fields.

## Approach

- Explored and visualized demand patterns, including quarterly trends.
- Prepared store-level daily series; encoded categorical features and reviewed feature correlations. Removed a highly correlated competitor-pricing feature.
- Compared two forecasting methods: Prophet with business regressors and rolling time-series cross-validation, and per-store LSTM neural networks.
- For the LSTMs, used a chronological 80/20 split, training-only MinMax scaling, 30-day input windows, and early stopping.

## Results

For Store S001, the notebook reports:

| Model | MAE | RMSE |
|---|---:|---:|
| Prophet | 19.39 | 24.64 |
| LSTM | 18.95 | 23.76 |

These are preliminary **in-sample** results: the final comparison evaluates fitted-period predictions, so they do not establish performance on unseen data. A like-for-like held-out evaluation is the next step before using either model operationally.

## Challenges and tools

Preparing daily time series required aggregating product records by store and date, aligning 30-day LSTM windows, and cleaning encoded features, including duplicate columns and categorical booleans. Tools: Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Prophet, and TensorFlow/Keras.

**Files:** [`model.ipynb`](model.ipynb) contains the analysis and models; [`retail_store_inventory.csv`](retail_store_inventory.csv) is the source dataset.
