# 🏦 Bank Risk Analytics

A hands-on data science project analysing the financial health and risk of banks using **Python** — from data wrangling and econometrics to machine learning — built step by step as I learn data science, applied to my field of banking and financial risk.

> ⚠️ All datasets in this repository are **synthetic** and created for learning purposes only. They mimic the structure of real bank data: a bank panel (8 banks × 7 years) and a loan-level dataset (5,000 loans).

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

## 📁 Project structure

| Folder / file | Description |
|---|---|
| `data/` | Bank panel dataset (Excel) and loan-level dataset (CSV) |
| `notebooks/00_python_review.ipynb` | Python basics: lists, dictionaries, functions, loops |
| `notebooks/01_pandas_basics.ipynb` | DataFrames, filtering, sorting, new columns |
| `notebooks/02_pandas_panel.ipynb` | Panel data, `groupby`, missing values |
| `notebooks/03_visualization.ipynb` | Line, bar and scatter charts with matplotlib |
| `notebooks/04_econometrics.ipynb` | OLS regression and fixed effects with statsmodels |
| `notebooks/05_panel_models.ipynb` | Panel models (Pooled, FE, RE), Hausman test, clustered SE |
| `notebooks/06_credit_risk_ml.ipynb` | Credit risk model: logistic regression, confusion matrix, thresholds, ROC and AUC |
| `econometrics_review/` | Econometrics theory reviewed through Python simulations |
| `figures/` | Saved charts |
| `LEARNING_LOG.md` | What I learned in each lesson, including mistakes and bugs I caught |

## 🛠️ Tools

Python · pandas · NumPy · matplotlib · statsmodels · linearmodels · scikit-learn · Jupyter · Git & GitHub

## 🗺️ Roadmap

- [x] Python fundamentals
- [x] Data wrangling with pandas
- [x] Data visualization
- [x] Econometrics with statsmodels and linearmodels (panel regression)
- [x] Machine learning: credit risk model with logistic regression (ROC / AUC)
- [ ] Machine learning: categorical features and tree-based models (Random Forest)
- [ ] Interactive dashboard with Streamlit

## 👤 Author

**Naeim Abbas Panah**

- 🎓 MSc in Banking, Allameh Tabataba'i University
- 💼 Professional background in banking and financial analysis
- 📈 Research interests: financial stability, banking risk, behavioral economics
- 🔗 ORCID: [0000-0001-8098-8386](https://orcid.org/0000-0001-8098-8386)