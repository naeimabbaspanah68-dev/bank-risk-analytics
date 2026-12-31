# 🏦 Bank Risk Analytics

A hands-on data science project analysing the financial health and risk of banks using **Python** — from data wrangling and econometrics to machine learning — built step by step as I learn data science, applied to my field of banking and financial risk.

> ⚠️ All datasets in this repository are **synthetic** and created for learning purposes only. They mimic the structure of real bank data: a bank panel (8 banks × 7 years) and a loan-level dataset (5,000 loans).

## 🖥️ Interactive dashboard

![Loan default risk dashboard](figures/dashboard.png)

Enter a customer's details and the dashboard shows the default probability, a risk level and a SHAP chart that explains the score. It uses the logistic regression model from this project (test AUC 0.86).

**Run it on your computer:**

```bash
git clone https://github.com/naeimabbaspanah68-dev/bank-risk-analytics.git
cd bank-risk-analytics
pip install -r requirements.txt
streamlit run app.py
```

Risk levels: low below 10%, medium from 10% to 50%, high from 50%. These cut-offs are illustrative; in a real bank they would depend on the cost of each type of error.

## 📊 Sample results

### Return on assets by bank

![ROA by bank](figures/roa_by_bank.png)

### Average NPL ratio by bank

![NPL by bank](figures/npl_by_bank.png)

**Key findings (bank panel):**

- Two banks (B and E) were loss-making in **every year** of the sample.
- Banks with higher **non-performing loan (NPL) ratios** show lower profitability (negative correlation between NPL ratio and ROA).
- Bank E's equity ratio fell from ~4.5% to ~3%, as persistent losses eroded its capital.
- Panel regressions: an F-test rejected pooled OLS and a Hausman test (χ²(3) = 34.55, p < 0.001) selected fixed effects.

### Credit risk model: ROC curve

![ROC curve](figures/roc_curve.png)

**Key findings (credit risk model):**

- A logistic regression with three borrower features reaches **AUC = 0.854** (Gini = 0.71); credit score alone reaches AUC = 0.746.
- Accuracy is misleading on imbalanced data: a model that always predicts "no default" scores 86.9%, almost the same as the trained model.
- Lowering the decision threshold from 0.5 to 0.1 raises recall (defaults caught) from 25% to 87%, at the cost of precision; the right threshold depends on the cost of each type of error.
- Using all 12 features (with one-hot encoded collateral and sector, standardized) raises AUC only slightly, to **0.860**: credit score and debt-to-income carry most of the signal.

### Model comparison: logistic regression vs tree-based models

![ROC model comparison](figures/roc_model_comparison.png)

| Model | Test AUC |
|---|---|
| Logistic regression (all features) | **0.860** |
| Random forest (300 trees, `min_samples_leaf=20`) | 0.849 |
| Decision tree (depth 3) | 0.795 |
| Deep decision tree (no depth limit) | 0.618 |

**Key findings (tree-based models):**

- A single unrestricted tree **overfits**: train AUC = 1.00 but test AUC = 0.62 (19 levels, 415 leaves).
- A random forest averages 300 trees and fixes most of the overfitting (test AUC 0.62 → 0.83); limiting leaf size raises it to 0.85.
- Logistic regression is still slightly better: the default risk in this data changes smoothly with the features, which suits a linear model.
- Both approaches agree on the main drivers of default: **credit score** and **debt-to-income**.

### Cross-validation and gradient boosting

![CV vs test AUC](figures/cv_vs_test_auc.png)

| Model | CV mean AUC (5 folds) | CV std | Test AUC |
|---|---|---|---|
| Logistic regression (scaled, in a pipeline) | **0.869** | 0.016 | **0.860** |
| Gradient boosting (200 trees, learning rate 0.05, depth 2) | 0.857 | 0.016 | 0.859 |
| Random forest (300 trees, `min_samples_leaf=20`) | 0.851 | 0.020 | 0.849 |

**Key findings (cross-validation):**

- One train/test split can mislead: the same model's AUC ranged from 0.844 to 0.894 across five folds.
- Logistic regression beat both tree ensembles in **all five folds**, so its lead is not due to a lucky split.
- On the single test set, gradient boosting and logistic regression look almost equal (0.859 vs 0.860); cross-validation separates them more clearly.
- Scaling sits inside a scikit-learn `Pipeline`, so it is refitted on each training fold and never sees the validation fold.

### Explaining the model with SHAP

![SHAP beeswarm](figures/shap_beeswarm.png)

Each dot is one test loan. Red means a high value of the feature, blue a low value; dots to the right of zero raise the predicted default risk.

**Why was loan 3409 flagged?** The model gives it a 93.6% default probability, and it did default.

![SHAP waterfall for loan 3409](figures/shap_waterfall_loan_3409.png)

**Key findings (SHAP, logistic regression, log-odds scale):**

- **Debt-to-income** and **credit score** drive the model almost equally (mean |SHAP| 1.08 and 1.07); collateral comes third (0.36).
- All directions match banking intuition: higher debt raises risk; a higher credit score, collateral and longer employment lower it.
- For loan 3409, a credit score of 300 (the lowest in the data) adds 4.76 to the log-odds. With an average score, its predicted default probability would be about 11%.
- SHAP explains the model's prediction, not the true cause of default.

### A depth-3 decision tree

![Decision tree](figures/decision_tree_depth3.png)

The riskiest group: credit score ≤ 476 and debt-to-income > 0.62 (83% default rate). The safest: credit score > 553, debt-to-income ≤ 0.73 and loan amount ≤ 9,688 (2.7% default rate).

## 📁 Project structure

| Folder / file | Description |
|---|---|
| `app.py` | Interactive dashboard built with Streamlit |
| `requirements.txt` | Libraries needed to run the dashboard |
| `data/` | Bank panel dataset (Excel) and loan-level dataset (CSV) |
| `notebooks/00_python_review.ipynb` | Python basics: lists, dictionaries, functions, loops |
| `notebooks/01_pandas_basics.ipynb` | DataFrames, filtering, sorting, new columns |
| `notebooks/02_pandas_panel.ipynb` | Panel data, `groupby`, missing values |
| `notebooks/03_visualization.ipynb` | Line, bar and scatter charts with matplotlib |
| `notebooks/04_econometrics.ipynb` | OLS regression and fixed effects with statsmodels |
| `notebooks/05_panel_models.ipynb` | Panel models (Pooled, FE, RE), Hausman test, clustered SE |
| `notebooks/06_credit_risk_ml.ipynb` | Credit risk model: logistic regression, confusion matrix, thresholds, ROC and AUC, one-hot encoding, scaling |
| `notebooks/07_decision_tree_random_forest.ipynb` | Decision trees, overfitting, random forest, feature importance, model comparison |
| `notebooks/08_cross_validation_boosting.ipynb` | Stratified k-fold cross-validation, pipelines, gradient boosting, final model comparison |
| `notebooks/09_shap_explainability.ipynb` | Model explanation with SHAP: base value, waterfall for one loan, beeswarm for all loans, comparison with coefficients |
| `econometrics_review/` | Econometrics theory reviewed through Python simulations |
| `figures/` | Saved charts |
| `LEARNING_LOG.md` | What I learned in each lesson, including mistakes and bugs I caught |
| `PYTHON_CHEATSHEET.md` | Personal quick reference of the commands used in this project (in Persian) |

## 🛠️ Tools

Python · pandas · NumPy · matplotlib · statsmodels · linearmodels · scikit-learn · SHAP · Streamlit · Jupyter · Git & GitHub

## 🗺️ Roadmap

- [x] Python fundamentals
- [x] Data wrangling with pandas
- [x] Data visualization
- [x] Econometrics with statsmodels and linearmodels (panel regression)
- [x] Machine learning: credit risk model with logistic regression (ROC / AUC)
- [x] Machine learning: categorical features and tree-based models (decision tree, random forest)
- [x] Machine learning: cross-validation and gradient boosting
- [x] Machine learning: model explanation (SHAP)
- [x] Interactive dashboard with Streamlit

## 👤 Author

**Naeim Abbas Panah**

- 🎓 MSc in Banking, Allameh Tabataba'i University
- 💼 Professional background in banking and financial analysis
- 📈 Research interests: financial stability, banking risk, behavioral economics
- 🔗 ORCID: [0000-0001-8098-8386](https://orcid.org/0000-0001-8098-8386)