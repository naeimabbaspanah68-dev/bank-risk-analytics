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

**Part D — all features:** `drop` (ID and target), `pd.get_dummies(..., drop_first=True)` for text columns, `StandardScaler` (fit on train only), standardized coefficients. AUC rose only from 0.854 to 0.860.

- Without scaling, logistic regression gave a `ConvergenceWarning`; the warning itself suggested scaling the data.
- The dropped (reference) category is the first one **alphabetically**, and other categories are read relative to it.

**Practice exercise (outside the repo):** I repeated the whole lesson on a new dataset (3,000 credit-card customers) with my own variable names. The model never predicted a default at the 0.5 threshold (maximum probability 0.47), so accuracy equalled the "always no default" model exactly; AUC (0.74) showed the model had still learned something.

## Lesson 8 — Decision trees and random forest (`07_decision_tree_random_forest.ipynb`)

**Learned:** how a decision tree chooses its own questions (Gini impurity), `max_depth`, drawing a tree with `plot_tree`, overfitting (train vs test AUC), random forest (bootstrap samples + random features per split, averaged), `n_estimators`, `min_samples_leaf`, `feature_importances_`, several ROC curves on one chart (`plt.subplots`, `ax=`).

**Results (test AUC):** logistic regression 0.860 · tuned random forest 0.849 · tree depth 3 0.795 · deep tree 0.618.

**Key insights:**

- A deep tree memorised the training data: train AUC = 1.0, test AUC = 0.62. **Never judge a model on its training data.**
- Averaging 300 overfitted trees gave test AUC 0.83; 3,000 trees added only 0.005 (diminishing returns, 10× slower).
- Restricting the model (`min_samples_leaf=20`) lowered train AUC (1.0 → 0.92) but raised test AUC (0.83 → 0.85).
- A more complex model is not automatically better: logistic regression is a strong baseline when relationships are smooth.
- Feature importance has no sign (direction) and tends to understate binary variables such as collateral.

**Bugs caught:**

- `plt(...)` instead of `plt.title(...)` → `TypeError: 'module' object is not callable`.
- `plt.titel` → `AttributeError` (spelling).
- `plt.xlabel` instead of `plt.ylabel`: no error, but the x-axis label was silently replaced. Always look at the output.
- Assigned the test data to `X_train_sc` → `ValueError: inconsistent numbers of samples: [1250, 3750]`.
- A forgotten `savefig` line was caught by checking the changed files before committing.


## Lesson 9 — Cross-validation and gradient boosting (`08_cross_validation_boosting.ipynb`)

**Learned:** stratified 5-fold cross-validation (`StratifiedKFold`, `cross_val_score`), pipelines (`make_pipeline`) to keep scaling inside each fold, gradient boosting (`GradientBoostingClassifier`: `n_estimators`, `learning_rate`, `max_depth`), building a results table from a dictionary, and keeping the test set untouched for the final exam.

**Results:**

| Model | CV mean AUC | CV std | Test AUC |
|---|---|---|---|
| Logistic regression | 0.869 | 0.016 | 0.860 |
| Gradient boosting (tuned) | 0.857 | 0.016 | 0.859 |
| Random forest | 0.851 | 0.020 | 0.849 |

**Key insights:**

- A single split is one exam: the same model scored between 0.844 and 0.894 depending on the fold.
- The gap between logistic regression and the forest on one split (0.011) was smaller than the fold-to-fold noise (std 0.016); comparing fold by fold showed logistic regression winning **5 out of 5** (the idea of a paired test).
- Both models moved up and down together across folds: some folds are simply harder.
- Boosting builds small trees one after another, each correcting the errors of the previous ones; random forest builds large trees independently and averages them.
- Shallower trees and a smaller learning rate improved boosting (0.851 → 0.857), but it still did not beat logistic regression on this smooth, near-linear data.
- Tuning many settings on the same folds can make results look better by luck; that is why the test set stays untouched until the end.

## Lesson 10 — Explaining the model with SHAP (`09_shap_explainability.ipynb`)

**Learned:** SHAP values (the contribution of each feature to one prediction), `shap.LinearExplainer`, background data (`shap.maskers.Independent`), base value, waterfall plot (one loan), beeswarm plot (all loans), mean absolute SHAP as an importance measure, `axis=0`, finding a row with `index.get_loc`.

**Results:** base value = -2.92, exactly equal to the model's intercept. Loan 3409: predicted default probability 0.936; credit score +4.76, debt-to-income +1.24, collateral -0.31 (log-odds).

**Key insights:**

- Base value + sum of the SHAP values = the model's score for that loan. Contributions are in log-odds, not in percentage points.
- With standardized features, the base value equals the intercept, because every feature mean is zero.
- The score of the average loan (about 5% probability) is not the average default rate (about 13%): the logistic transformation is not linear.
- The main reason for one loan is not always the main driver of the whole model: credit score dominated loan 3409, while debt-to-income ranks first overall by a tiny margin.
- Coefficients measure the effect of one standard deviation; mean |SHAP| also reflects how the data are spread.
- SHAP explains the model, not causality.

**Watch out:**

- Colours mean different things: in a waterfall, red raises the risk; in a beeswarm, red is a high feature value.
- By default SHAP samples only 100 background rows; `max_samples=3750` uses all of the training data.
- SHAP plots call `show()` themselves; use `show=False` before `savefig()`.
- `loan_id` starts at 1 but the pandas index starts at 0, so loan 3409 is row 3408.

## Lesson 11 — Interactive dashboard with Streamlit (`app.py`)

**Learned:** building a web page in pure Python (`st.title`, `st.write`, `st.metric`, `st.columns`, `st.caption`), collecting inputs (`slider`, `number_input`, `selectbox`), caching a model with `@st.cache_resource`, showing a matplotlib figure with `st.pyplot`, `if` / `elif` / `else`, and `requirements.txt`.

**Result:** a dashboard that returns the default probability, a risk level and a SHAP explanation for any customer. With the same model, an average customer scores 3.9%; lowering only the credit score to 500 gives 19.5%, and to 400 gives 51.6%.

**Key insights:**

- Streamlit reruns the whole file after every change, so the model is trained once inside a cached function.
- A new customer must have exactly the same 12 columns, in the same order, as the training data (`reindex`).
- **Silent bug to avoid:** `get_dummies(..., drop_first=True)` on a single row drops the only category, so a customer with collateral would be scored as having none.
- The new customer is only transformed with the scaler; it is never used to fit it.
- Input ranges follow the training data, so the model is not asked about customers it has never seen.

**Mistakes I made:**

- Created `app.py` inside `notebooks/` instead of the main folder.
- Indented three lines inside the function by 8 spaces instead of 4 → `IndentationError`.
- Returned five values from the function but received only four (caught before running) → would be `ValueError: too many values to unpack`.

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
| `TypeError: 'module' object is not callable` | called a library instead of one of its functions | `plt("...")` instead of `plt.title("...")` |
| `ValueError: inconsistent numbers of samples` | X and y have different row counts | train and test data mixed up |
| `ValueError: too many values to unpack` | a function returned more values than I received | forgot to add the new name on the left of `=` |
| `ConvergenceWarning` (warning, not error) | model did not finish optimising | unscaled features |

**Reading tracebacks:** look at the first arrow in *my* code and the last line of the message.

---

## ⏭️ Next steps

- [ ] Full econometrics review (theory and math) — `econometrics_review/`
- [x] Machine learning: credit risk model with scikit-learn
- [x] Tree-based models: decision tree and random forest
- [x] Cross-validation and gradient boosting
- [x] Model explanation with SHAP
- [x] Interactive dashboard with Streamlit