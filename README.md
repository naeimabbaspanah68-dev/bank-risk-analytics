# 🏦 Bank Risk Analytics

A hands-on data science project analysing the financial health and risk of banks using **Python** and **pandas** — built step by step as I learn data science, applied to my field of banking and financial risk.

> ⚠️ The dataset in this repository is **synthetic** and created for learning purposes only. It mimics the structure of real bank financial statements (8 banks × 7 years).

## 📊 Sample results

### Return on assets by bank
![ROA by bank](figures/roa_by_bank.png)

### Average NPL ratio by bank
![NPL by bank](figures/npl_by_bank.png)

**Key findings:**
- Two banks (B and E) were loss-making in **every year** of the sample.
- Banks with higher **non-performing loan (NPL) ratios** show lower profitability (negative correlation between NPL ratio and ROA).
- Bank E's equity ratio fell from ~4.5% to ~3%, as persistent losses eroded its capital.

## 📁 Project structure

| Folder / file | Description |
|---|---|
| `data/` | Bank panel dataset (Excel) |
| `notebooks/00_python_review.ipynb` | Python basics: lists, dictionaries, functions, loops |
| `notebooks/01_pandas_basics.ipynb` | DataFrames, filtering, sorting, new columns |
| `notebooks/02_pandas_panel.ipynb` | Panel data, `groupby`, missing values |
| `notebooks/03_visualization.ipynb` | Line, bar and scatter charts with matplotlib |
| `notebooks/04_econometrics.ipynb` | OLS regression and fixed effects with statsmodels |
| `notebooks/05_panel_models.ipynb` | Panel models (Pooled, FE, RE), Hausman test, clustered SE |
| `figures/` | Saved charts |

## 🛠️ Tools
Python · pandas · matplotlib · Jupyter · Git & GitHub

## 🗺️ Roadmap
- [x] Python fundamentals
- [x] Data wrangling with pandas
- [x] Data visualization
- [x] Econometrics with statsmodels (panel regression)
- [ ] Machine learning: credit risk model with scikit-learn
- [ ] Interactive dashboard with Streamlit

## 👤 Author
**Naeim Abbas Panah**
- 🎓 MSc in Banking, Allameh Tabataba'i University
- 💼 Professional background in banking and financial analysis
- 📈 Research interests: financial stability, banking risk, behavioral economics
- 🔗 ORCID: [0000-0001-8098-8386](https://orcid.org/0000-0001-8098-8386)