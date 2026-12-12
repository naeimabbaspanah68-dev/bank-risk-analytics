# 📓 Learning Log

A record of what I learned while building this project — concepts, mistakes, and key takeaways.

---

## Lesson 0 — Setup (Dec 10, 2026)

**Learned:** Anaconda, VS Code + Jupyter, Git configuration, creating and cloning a GitHub repository.

**Key Git cycle:** `git add .` → `git commit -m "message"` → `git push`

**Takeaway:** Every lesson ends with a commit — GitHub is the permanent archive of my work.

## Lesson 1 — Python review (`00_python_review.ipynb`)

**Learned:** lists, dictionaries, functions (`def` / `return`), `for` loops, `if/else`, `round()`.

**Mistakes I made:**

- Missing commas between list items → `SyntaxError`
- Writing the formula inside the function definition (`def roa(net_income / assets)`)
- Passing strings instead of values (`"equity"` vs `b["equity"]`) → `TypeError`

**Takeaway:** function parameters only exist inside the function.

## Lesson 2 — pandas basics (`01_pandas_basics.ipynb`)

**Learned:** `pd.DataFrame`, `info()`, `describe()`, selecting columns, creating new columns (vectorization), filtering with boolean masks, `sort_values()`, `.round()`.

**Takeaway:** a 10-line loop becomes one line in pandas: `df["roa"] = df["net_income"] / df["assets"]`

**Notebook rule:** only the last line of a cell is displayed.

## Lesson 3 — Panel data (`02_pandas_panel.ipynb`)

**Learned:** `pd.read_excel`, relative paths (`../data/`), `groupby` + `sum` / `mean` / `agg`, `pct_change()`, missing values (`isna()`, `dropna()`).

**Key insight:** NaN propagates through calculations instead of raising an error.

**Silent bug:** `df["year"] == "1402"` (text) returns an empty table — `year` is a number. Always check `.shape` after filtering.

## Lesson 4 — Visualization (`03_visualization.ipynb`)

**Learned:** line, bar (`barh`) and scatter charts with matplotlib; `pivot` (long → wide); reference lines (`axhline`, `axvline`); percentage axis formatting; `plt.savefig()`; creating folders with `os.makedirs()`.

**Rule:** call `savefig()` **before** `plt.show()`.

**Finding:** NPL ratio and ROA are negatively correlated across banks.

## Lesson 5 — Econometrics (`04_econometrics.ipynb`)

**Learned:** OLS with `statsmodels` formulas, reading the summary table (vs. EViews), multiple regression, fixed effects with dummies (`C(bank)`, `C(year)`), R² vs adjusted R².

**Key insight:** observations with NaN are dropped automatically — models with different samples are not directly comparable.

## Lesson 6 — Panel models (`05_panel_models.ipynb`)

**Learned:** `linearmodels` (PooledOLS, PanelOLS, RandomEffects), MultiIndex panels, `compare()`, writing my own **Hausman test** function, clustered standard errors, two-way fixed effects.

**Results:** F-test rejected pooled OLS; Hausman test (χ²(3) = 34.55, p < 0.001) selected fixed effects.

**Bugs caught:**

- A column was accidentally overwritten (`npl_ratio` replaced by equity ratio) — found by comparing with earlier results.
- Hausman degrees of freedom were 4 instead of 3 because the intercept (`Intercept`, not `const`) was included.

**Takeaway:** always sanity-check numbers and degrees of freedom.

## Lesson 7 — Credit risk with machine learning (`06_credit_risk_ml.ipynb`)

**Learned:** econometrics (inference) vs machine learning (prediction), train/test split, `stratify`, logistic regression with scikit-learn, `predict` vs `predict_proba`, confusion matrix, recall and precision, decision thresholds, ROC curve, AUC and Gini.

**Key insights:**

- Accuracy is misleading with imbalanced data: a model that always predicts "no default" scored 86.9%, almost the same as my model (87.8%).
- My model caught only 25% of defaults at the default 0.5 threshold. Lowering the threshold to 0.1 raised recall to 87% but cut precision to 29%.
- The best threshold depends on the cost of each error (loss from a missed default vs. profit lost on a rejected good customer).
- AUC = 0.854 (3 features) vs 0.746 (credit score only): debt-to-income and employment add independent information.

**Bugs caught:**

- Used `X` instead of `X_cs` in the split: a silent bug that would have trained a 3-feature model under a 1-feature name. Checking `.shape` catches this.
- Forgot `[:, 1]` after `predict_proba` → shape (1250, 2) error.

---

## 🐞 Error types I have learned to read

| Error | Meaning | Usual cause |
|---|---|---|
| `SyntaxError` | Python grammar broken | missing comma, bracket or parenthesis |
| `IndentationError` | wrong leading spaces | extra indentation |
| `NameError` | variable not found | typo or missing quotes |
| `TypeError` | wrong data type | dividing text by text |
| `AttributeError` | method doesn't exist | misspelled method (`sort_value`) |
| `ValueError` | invalid / missing argument | `scatter` without `y` |
| `FileNotFoundError` | wrong path | folder in the wrong place |
| `ModuleNotFoundError` | library not found | wrong name or not installed |

**Reading tracebacks:** look at the first arrow in *my* code and the last line of the message.

---

## ⏭️ Next steps

- [ ] Full econometrics review (theory and math) — `econometrics_review/`
- [ ] Machine learning: credit risk model with scikit-learn
- [ ] Interactive dashboard with Streamlit