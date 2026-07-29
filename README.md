# Bad Debt Prediction 💳

A machine learning project that predicts whether a customer's debt will turn **bad** (default) using credit bureau data and customer information. Built with CatBoost, XGBoost, LightGBM, and scikit-learn, with MLflow experiment tracking and SHAP explainability.

---

## Business Problem

Financial institutions face significant losses from customers who default on their debts. Identifying high-risk customers **before** they default allows lenders to:

- Adjust credit limits or lending terms
- Prioritize collection efforts on at-risk accounts
- Reduce overall portfolio risk

However, bad debt prediction is challenging because defaulting customers are a small minority (~8%) of the total portfolio, making this a **class-imbalanced binary classification** problem.

This project builds and compares multiple models to find the best balance between catching defaults (recall) and avoiding false alarms (precision).

---

## Features

- End-to-end ML pipeline from raw data to trained model
- Data merging from multiple sources (primary dataset + supplemental info)
- Automated data cleaning, imputation, and feature engineering
- Multi-model comparison tournament (4 algorithms × 6 dataset variants = 24 experiments)
- Feature importance analysis using CatBoost native split-weight metrics
- Class imbalance handling via `scale_pos_weight` and `auto_class_weights`
- MLflow experiment tracking with logged params, metrics, and models
- SHAP explainability plots for the champion model
- Model export for deployment (`.cbm` format)

---

## Tech Stack

| Category | Tools |
|----------|-------|
| Language | Python 3.10+ |
| ML Models | CatBoost, XGBoost, LightGBM, HistGradientBoosting |
| Data | pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Experiment Tracking | MLflow |
| Explainability | SHAP |
| Data Format | Excel (`.xlsm`, `.xlsx`), Parquet |

---

## Model Workflow

```
Raw Data (Excel)
    │
    ▼
┌────────────────────┐
│  Data Merging      │  LEFT JOIN on Customer ID
│  (convert script)  │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  Data Cleaning     │  Remove duplicates (3,167)
│                    │  Handle merge column conflicts
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  EDA & Target      │  Filter to Good/Bad outcomes
│  Transformation    │  Map: Good=0, Bad=1
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  Feature           │  Drop cols with >60% missing
│  Engineering       │  Separate numeric/categorical
│                    │  Impute: median / mode
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  Initial CatBoost  │  Native categorical handling
│  Training          │  Extract top features
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  Model Tournament  │  4 models × 6 dataset variants
│  (24 experiments)  │  Tracked via MLflow
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  Best Model        │  CatBoost on CR22 + Top Features
│  Evaluation        │  Confusion Matrix, ROC, SHAP
└────────┬───────────┘
         │
         ▼
   Model Export
   (best_catboost.cbm)
```

---

## Dataset Variants Tested

| # | Dataset | Description |
|---|---------|-------------|
| 1 | CR21 Only | Credit bureau features (CR21 window) |
| 2 | CR22 Only | Credit bureau features (CR22 window) |
| 3 | CR21 + Additional Info | CR21 + primary application features |
| 4 | CR22 + Additional Info | CR22 + primary application features |
| 5 | CR21 + Top Features | CR21 + top 10 most important features |
| 6 | CR22 + Top Features | CR22 + top 20 most important features |

---

## Model Results

**Best Model:** CatBoost on Dataset 6 (CR22 + Top Features)

| Metric | Score |
|--------|-------|
| F1 Score | 0.2715 |
| AUC-ROC | 0.7566 |
| Recall (Bad Debt) | 0.64 |
| Precision (Bad Debt) | 0.17 |
| Accuracy | 0.71 |

> **Note:** An F1 of ~0.27 is expected for heavily imbalanced credit risk datasets. The model achieves 64% recall on defaults — meaning it catches nearly two-thirds of bad debts — while maintaining a 75.7% AUC-ROC, which is considered strong for this domain.

**Confusion Matrix (Best Model):**

|  | Predicted Good | Predicted Bad |
|--|---------------|--------------|
| **Actual Good** | 12,111 | 4,785 |
| **Actual Bad** | 554 | 973 |

---

## Folder Structure

```
Bad_debt/
├── bad_debt.ipynb              # Main ML pipeline notebook
├── convert (1).py              # Data merging script (Excel → Parquet)
├── best_catboost.cbm           # Trained CatBoost model (best)
├── model_features.pkl          # Saved feature list for inference
├── requirements.txt            # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

**Not tracked in git** (generated or too large):
- `merged_production_data.parquet` — Merged dataset (generate via convert script)
- `mlflow.db` — MLflow tracking database (generated during training)
- `mlflow_artifacts/` — MLflow artifact storage
- `Data.xlsm`, `Additional_Info.xlsx` — Raw data files (not included)

---

## Installation

### Prerequisites

- Python 3.10 or higher
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/<your-username>/Bad_debt.git
cd Bad_debt

# Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

---

## How to Run

### 1. Prepare the Data

Place your raw data files in the project root:
- `Data.xlsm` — Primary customer dataset
- `Additional_Info.xlsx` — Supplemental customer information

Then run the merge script:

```bash
python "convert (1).py"
```

This creates `merged_production_data.parquet`.

### 2. Run the ML Pipeline

Open and run the notebook:

```bash
jupyter notebook bad_debt.ipynb
```

The notebook walks through the full pipeline — from data loading to model export.

### 3. View MLflow Dashboard (Optional)

After running the MLflow cells in the notebook:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Then open `http://localhost:5000` in your browser to view experiment results.

---

## Top Features (by Importance)

| Rank | Feature | Importance |
|------|---------|------------|
| 1 | RISK_SCORE | 17.82 |
| 2 | SCORE_CR22 | 14.91 |
| 3 | NO_SCORE | 6.20 |
| 4 | RISK_RELATIVE_CR21 | 5.25 |
| 5 | RISK_RELATIVE_ODDS_CR21 | 5.02 |
| 6 | NO_MONTHS_VCR258 | 4.50 |
| 7 | DOC_TYPE | 3.17 |
| 8 | DEROGATORIES | 2.91 |
| 9 | NO_MONTHS_OLDEST_ACCOUNT | 2.60 |
| 10 | NO_ADDRESS_AT_MONTHS | 2.08 |

---

## What I Learned

- Handling severe class imbalance (~92% vs ~8%) in real-world credit data
- Native categorical feature handling with CatBoost (no one-hot encoding needed)
- Systematic model comparison across multiple dataset configurations
- Using MLflow to track and compare experiment results at scale
- SHAP values for model interpretability in credit risk decisions
- Feature engineering strategies: missing value thresholds, cardinality filters

---

## Future Improvements

- Tune hyperparameters with Optuna or GridSearchCV
- Try threshold tuning to optimize the precision-recall trade-off
- Add SMOTE or other resampling techniques for the minority class
- Build a Streamlit or FastAPI app for real-time predictions
- Add cross-validation for more robust performance estimates
- Explore additional feature engineering (interaction terms, binning)

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Author

**Prabhakar**

Built as a data science portfolio project demonstrating end-to-end ML pipeline development for credit risk analysis.
