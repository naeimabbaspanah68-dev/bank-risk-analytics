# 🐍 Python Cheat Sheet — مرجع سریع کتابخونه‌ها

یه مرجع شخصی از پرکاربردترین دستورهای هر کتابخونه: هر دستور چی کار می‌کنه و کجا به کار میاد.

**راهنمای علامت‌ها:**

- ✅ توی همین پروژه ازش استفاده کردم (شماره‌ی نوت‌بوک داخل پرانتز)
- 🔜 هنوز استفاده نکردم، ولی خیلی رایجه و به‌زودی لازم می‌شه

---

## فهرست

1. [پایتون پایه](#1-پایتون-پایه)
2. [pandas — کار با جدول](#2-pandas--کار-با-جدول)
3. [NumPy — محاسبات عددی](#3-numpy--محاسبات-عددی)
4. [matplotlib — نمودار](#4-matplotlib--نمودار)
5. [statsmodels — اقتصادسنجی](#5-statsmodels--اقتصادسنجی)
6. [linearmodels — داده‌ی پنل](#6-linearmodels--داده‌ی-پنل)
7. [scipy.stats — توزیع‌های آماری](#7-scipystats--توزیعهای-آماری)
8. [scikit-learn — یادگیری ماشین](#8-scikit-learn--یادگیری-ماشین)
9. [os — فایل و پوشه](#9-os--فایل-و-پوشه)
10. [Jupyter و VS Code](#10-jupyter-و-vs-code)
11. [Git](#11-git)
12. [Streamlit — داشبورد](#12-streamlit--داشبورد)

---

## 1. پایتون پایه

بدون import در دسترسن.

| دستور | چی کار می‌کنه | مثال |
|---|---|---|
| ✅ `x = 5` | ساختن متغیر | `rate = 0.18` |
| ✅ `[ ]` | لیست: مجموعه‌ی مرتب | `rates = [0.12, 0.15]` |
| ✅ `{ }` | دیکشنری: جفت‌های کلید و مقدار | `bank = {"name": "A", "car": 0.08}` |
| ✅ `lst[0]` | عنصر اول (شماره‌گذاری از **صفر**) | `rates[1]` ← عنصر دوم |
| ✅ `dct["key"]` | مقدار یه کلید | `bank["car"]` |
| ✅ `def` / `return` | تعریف تابع (00) | `def roa(ni, a): return ni / a` |
| ✅ `for ... in ...:` | حلقه روی اعضا (00) | `for b in banks:` |
| ✅ `if / else` | شرط (00) | `if r < 0:` |
| ✅ `elif` | «وگرنه اگه»، شرط بعدی (app) | `elif p < 0.5:` |
| ✅ `print()` | چاپ (00) | `print("ROA:", r)` |
| ✅ `round(x, n)` | گرد کردن تا n رقم (00) | `round(0.08666, 4)` |
| ✅ `f"...{x}..."` | متن قالب‌دار (05) | `f"AUC = {auc:.3f}"` |
| ✅ `len()` | تعداد اعضا (05) | `len(common)` |
| ✅ `in` / `not in` | عضویت (05) | `v not in ("const", "Intercept")` |
| 🔜 `range(n)` | دنباله‌ی ۰ تا n−1 | `for i in range(10):` |
| 🔜 `type()` | نوع یه متغیر | `type(df)` |
| 🔜 `try / except` | گرفتن خطا بدون توقف برنامه | |

**عملگرها:** `==` برابری (مقایسه) · `=` ریختن مقدار · `!=` نابرابری · `**` توان · `//` تقسیم صحیح · `%` باقی‌مانده

---

## 2. pandas — کار با جدول

```python
import pandas as pd
```

### خوندن و ذخیره‌ی داده

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `pd.DataFrame(data)` | ساختن جدول از لیست یا دیکشنری (01) | داده‌ی دستی و تمرینی |
| ✅ `pd.read_excel(path, sheet_name=...)` | خوندن Excel (02) | داده‌ی بانک‌ها، بانک مرکزی |
| ✅ `pd.read_csv(path)` | خوندن CSV (06) | رایج‌ترین فرمت داده |
| 🔜 `df.to_excel(path, index=False)` | ذخیره به Excel | خروجی گرفتن برای گزارش |
| 🔜 `df.to_csv(path, index=False)` | ذخیره به CSV | |

### شناختن داده

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df.head(n)` | n ردیف اول (01) | اولین نگاه به داده |
| 🔜 `df.tail(n)` | n ردیف آخر | |
| ✅ `df.shape` | (تعداد ردیف، تعداد ستون) (01) | **چک کردن بعد از هر فیلتر** |
| ✅ `df.info()` | نوع ستون‌ها و تعداد خالی‌ها (01) | پیدا کردن عددهایی که متن خونده شدن |
| ✅ `df.describe()` | آمار توصیفی (01) | جدول آمار توصیفی مقاله |
| ✅ `df["col"].unique()` | مقدارهای یکتا (02) | لیست بانک‌ها یا سال‌ها |
| 🔜 `df["col"].value_counts()` | شمارش هر مقدار | چند وام توی هر بخش اقتصادی؟ |
| ✅ `df.columns` | اسم ستون‌ها | |

### انتخاب و فیلتر

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df["col"]` | یه ستون (Series) (01) | |
| ✅ `df[["a", "b"]]` | چند ستون (DataFrame) (01) | ورودی `X` مدل‌ها |
| ✅ `df[df["col"] > x]` | فیلتر با شرط (01) | بانک‌های زیان‌ده |
| 🔜 `df[(cond1) & (cond2)]` | دو شرط با هم («و») | زیان‌ده **و** سال ۱۴۰۲ |
| 🔜 `df[(cond1) \| (cond2)]` | یکی از دو شرط («یا») | |
| ✅ `df.loc[row, col]` | انتخاب با **اسم** ردیف و ستون (09) | مشخصات یه وام: `loans.loc[3408]` |
| ✅ `df.index.get_loc(name)` | این ردیف **چندمه**؟ (09) | پیدا کردن یه وام بعد از بُر خوردن داده |
| 🔜 `df.iloc[i, j]` | انتخاب با **شماره** ردیف و ستون | |
| ✅ `df.set_index(["a", "b"])` | تعیین ستون(ها) به‌عنوان index (03, 05) | ساختن پنل (بانک، سال) |
| 🔜 `df.reset_index()` | برگردوندن index به ستون معمولی | |

### ساختن و تغییر ستون

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df["new"] = df["a"] / df["b"]` | ستون جدید بدون حلقه (vectorization) (01) | ساختن نسبت‌های مالی |
| ✅ `.round(n)` | گرد کردن (01) | |
| ✅ `.astype(int)` | تغییر نوع داده (06) | True/False ← ۱ و ۰ |
| 🔜 `df.rename(columns={"old": "new"})` | تغییر اسم ستون | |
| ✅ `df.drop(columns=["col"])` | حذف ستون (06) | حذف شناسه و ستون جواب از X |

### مرتب‌سازی و گروه‌بندی

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df.sort_values("col", ascending=False)` | مرتب‌سازی (01) ⚠️ **values** با s | رتبه‌بندی بانک‌ها |
| ✅ `df.groupby("g")["col"].mean()` | آماره برای هر گروه (02) | میانگین ROA هر سال |
| ✅ `.agg(["mean", "min", "max", "std"])` | چند آماره با هم (02) | آمار توصیفی هر بانک |
| ✅ `.pct_change()` | درصد تغییر نسبت به ردیف قبل (02) | نرخ رشد سالانه |
| ✅ `df.pivot(index=, columns=, values=)` | جدول بلند ← پهن (03) | هر بانک یه ستون برای نمودار |
| 🔜 `pd.merge(df1, df2, on="key")` | ترکیب دو جدول (مثل VLOOKUP) | اضافه کردن نوع بانک از شیت دیگه |
| 🔜 `pd.concat([df1, df2])` | چسبوندن جدول‌ها زیر هم | |
| ✅ `pd.get_dummies(df, columns=[...], drop_first=True)` | ساختن متغیر دامی (one-hot) (06) ⚠️ دسته‌ی **اول الفبا** مرجع می‌شه | متغیرهای متنی برای مدل |
| ✅ `pd.Series(values, index=names)` | جفت کردن عددها با اسم‌ها (06, 07) | ضرایب یا اهمیت متغیرها |

### مقدارهای خالی (NaN)

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df.isna().sum()` | تعداد خالی‌ها در هر ستون (02) | **اولین چک روی هر داده** |
| ✅ `df[df.isna().any(axis=1)]` | ردیف‌هایی که حداقل یه خالی دارن (02) | |
| ✅ `df.dropna(subset=[...])` | حذف ردیف‌های خالی (05) | یکسان کردن نمونه |
| 🔜 `df.fillna(value)` | پر کردن خالی‌ها | |
| 🔜 `df["col"].interpolate()` | پر کردن با درون‌یابی | سری زمانی |

⚠️ **دو نکته:** NaN در محاسبات **منتقل** می‌شه و خطا نمی‌ده · `pandas.var()` پیش‌فرض بر **n−1** تقسیم می‌کنه.

---

## 3. NumPy — محاسبات عددی

```python
import numpy as np
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `np.log(x)` | لگاریتم طبیعی (04) | `size = log(assets)` |
| 🔜 `np.exp(x)` | تابع نمایی | |
| 🔜 `np.sqrt(x)` | جذر | انحراف معیار از واریانس |
| ✅ `np.mean()` / `np.var()` / `np.std()` | میانگین، واریانس، انحراف معیار (R1) ⚠️ `var` پیش‌فرض بر **n** تقسیم می‌کنه، `ddof=1` بده | |
| ✅ `np.random.default_rng(42)` | مولد عدد تصادفی با seed ثابت (R1) | **تکرارپذیری** شبیه‌سازی |
| ✅ `rng.normal(mean, sd, size)` | نمونه از توزیع نرمال (R1) | شبیه‌سازی |
| ✅ `rng.binomial(n, p, size)` | نمونه از دوجمله‌ای (R1) | شبیه‌سازی نکول |
| ✅ `np.cumsum()` | جمع تجمعی (R1) | قانون اعداد بزرگ |
| ✅ `np.linalg.inv(A)` | معکوس ماتریس (05) | فرمول هاسمن، (X′X)⁻¹ |
| ✅ `A @ B` | ضرب ماتریسی (05) | |
| 🔜 `A.T` | ترانهاده | X′ |
| 🔜 `np.array([...])` | ساختن آرایه | |
| 🔜 `np.where(cond, a, b)` | «اگه شرط بود a، وگرنه b» | ساختن ستون شرطی |
| 🔜 `np.corrcoef(x, y)` | ماتریس همبستگی | |

---

## 4. matplotlib — نمودار

```python
import matplotlib.pyplot as plt
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df.plot()` / `series.plot()` | رسم سریع از خود pandas (03) | |
| ✅ `kind="barh"` / `kind="scatter"` | نوع نمودار: میله‌ای افقی یا پراکنش (03) | |
| ✅ `marker="o"` | دایره روی نقطه‌ها (03) | |
| ✅ `figsize=(10, 5)` | اندازه‌ی نمودار (03) | |
| ✅ `plt.hist(x, bins=40, alpha=0.6, density=True)` | هیستوگرام (06) | توزیع احتمال‌ها |
| ✅ `plt.title()` / `plt.xlabel()` / `plt.ylabel()` | عنوان و برچسب محورها (03) | |
| ✅ `plt.legend()` | راهنمای نمودار (03) | |
| ✅ `plt.axhline(0)` / `plt.axvline(0)` | خط افقی / عمودی (03) | خط صفر |
| ✅ `plt.ylim(0.8, 0.9)` | محدوده‌ی محور عمودی (08) | دیده شدن تفاوت‌های کوچیک |
| ✅ `rot=0` | چرخش برچسب‌های محور افقی (08) | اسم‌های صاف زیر میله‌ها |
| ✅ `plt.savefig(path, dpi=150, bbox_inches="tight")` | ذخیره‌ی نمودار (03) ⚠️ **قبل از** `show()` | |
| ✅ `plt.show()` | نمایش نمودار (03) | |
| ✅ `fig, ax = plt.subplots(figsize=(7, 6))` | ساختن بوم و محور (07) | چند منحنی روی **یه** نمودار |
| ✅ `ax.set_title()` / `ax.legend()` / `ax.plot()` | دستور مستقیم به همون محور (07) | |
| ✅ `plt.figure(figsize=(20, 8))` | بوم بزرگ (07) | کشیدن درخت تصمیم |
| 🔜 `plt.grid(True)` | خطوط شبکه | |

---

## 5. statsmodels — اقتصادسنجی

```python
import statsmodels.formula.api as smf
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `smf.ols("y ~ x1 + x2", data=df).fit()` | رگرسیون OLS (04) | معادل `ls` در EViews |
| ✅ `C(var)` در فرمول | متغیر طبقه‌ای، دامی خودکار (04) | اثرات ثابت با LSDV |
| 🔜 `np.log(x)` در فرمول | تبدیل داخل فرمول | `"y ~ np.log(x)"` |
| 🔜 `x1:x2` / `x1*x2` | اثر متقابل | |
| ✅ `model.summary()` | جدول کامل نتایج (04) | |
| ✅ `model.params` / `.pvalues` / `.rsquared` | ضرایب، p-value، R² (04) | جدول‌سازی |
| 🔜 `.fit(cov_type="HC1")` | خطای استاندارد مقاوم (White) | ناهمسانی واریانس |
| 🔜 `smf.logit("y ~ x", data=df).fit()` | لاجیت | |

---

## 6. linearmodels — داده‌ی پنل

```python
from linearmodels.panel import PooledOLS, PanelOLS, RandomEffects, compare
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `df.set_index(["entity", "time"])` | آماده‌سازی پنل، **اول مقطع بعد زمان** (05) | |
| ✅ `PooledOLS.from_formula("y ~ 1 + x", data=panel).fit()` | Pooled OLS (05) ⚠️ `1 +` لازمه | |
| ✅ `PanelOLS.from_formula("... + EntityEffects", ...)` | اثرات ثابت مقطع (05) | |
| ✅ `+ TimeEffects` | اثرات ثابت زمان (05) | FE دوطرفه |
| ✅ `RandomEffects.from_formula(...)` | اثرات تصادفی (05) | |
| ✅ `.fit(cov_type="clustered", cluster_entity=True)` | خطای استاندارد خوشه‌ای (05) | |
| ✅ `compare({"name": model, ...})` | جدول مقایسه‌ی مدل‌ها (05) | جدول نتایج مقاله |
| ✅ `.params` / `.cov` | ضرایب و ماتریس واریانس‌کوواریانس (05) | آزمون هاسمن |

---

## 7. scipy.stats — توزیع‌های آماری

```python
from scipy import stats
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `stats.chi2.sf(x, df)` | p-value کای‌دو (05) | آزمون هاسمن |
| 🔜 `stats.norm.cdf(x)` | احتمال تجمعی نرمال | |
| 🔜 `stats.t.sf(x, df)` | p-value آماره‌ی t | |
| 🔜 `stats.ttest_ind(a, b)` | آزمون t دو نمونه | مقایسه‌ی دو گروه بانک |

---

## 8. scikit-learn — یادگیری ماشین

### الگوی کلی هر مدل

```python
model = SomeModel()               # ۱. ساختن مدل خالی
model.fit(X_train, y_train)       # ۲. یادگیری از داده‌ی آموزش
model.predict(X_test)             # ۳. پیش‌بینی روی داده‌ی جدید
```

⚠️ **قانون طلایی:** نمره‌ی مدل رو همیشه روی داده‌ی **آزمایش** بسنج. اگه AUC آموزش خیلی بیشتر از آزمایش بود، یعنی مدل **حفظ کرده** (overfitting).

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)` | تقسیم آموزش و آزمون (06) | **همیشه، قبل از هر مدل** |
| ✅ `LogisticRegression(max_iter=1000)` | رگرسیون لجستیک (06) | مدل پایه‌ی ریسک اعتباری |
| ✅ `.fit(X, y)` | آموزش مدل (06) | |
| ✅ `.predict(X)` | پیش‌بینی ۰ و ۱ با آستانه‌ی **۰.۵** (06) | |
| ✅ `.predict_proba(X)[:, 1]` | **احتمال** کلاس ۱ (06) ⚠️ `[:, 1]` یادت نره | احتمال نکول |
| ✅ `accuracy_score(y_true, y_pred)` | دقت (06) ⚠️ روی داده‌ی نامتوازن گمراه‌کننده‌ست | |
| ✅ `confusion_matrix(y_true, y_pred)` | ماتریس درهم‌ریختگی (06) | ردیف = واقعیت، ستون = پیش‌بینی |
| ✅ `recall_score` / `precision_score` | Recall و Precision (06) | |
| ✅ `roc_auc_score(y_true, y_prob)` | AUC (06) ⚠️ با **احتمال**، نه ۰ و ۱ | معیار استاندارد اعتبارسنجی |
| ✅ `RocCurveDisplay.from_predictions(y_true, y_prob, name=..., ax=ax)` | منحنی ROC (06, 07) | `ax=ax` برای چند مدل روی یه نمودار |
| ✅ `DecisionTreeClassifier(max_depth=3, random_state=42)` | درخت تصمیم (07) ⚠️ بدون `max_depth` **حفظ می‌کنه** | مدل قابل‌توضیح |
| ✅ `plot_tree(tree, feature_names=X.columns, class_names=[...], filled=True)` | کشیدن درخت (07) | |
| ✅ `.get_depth()` / `.get_n_leaves()` | عمق و تعداد برگ درخت (07) | |
| ✅ `RandomForestClassifier(n_estimators=300, min_samples_leaf=20, random_state=42, n_jobs=-1)` | جنگل تصادفی (07) | معمولاً قوی‌تر از یه درخت |
| 🔜 `OneHotEncoder()` | تبدیل متغیر متنی به دامی | |
| ✅ `StandardScaler()` + `.fit(X_train)` + `.transform(X)` | استانداردسازی (06, 07) ⚠️ `fit` **فقط روی آموزش** | رگرسیون لجستیک، نه درخت |
| ✅ `model.coef_[0]` | ضرایب مدل خطی (06) | با داده‌ی استاندارد قابل مقایسه‌ان |
| ✅ `make_pipeline(StandardScaler(), LogisticRegression())` | خط تولید: مقیاس‌بندی + مدل (08) | جلوگیری از **نشت داده** توی اعتبارسنجی متقاطع |
| ✅ `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` | قانون تقسیم به ۵ تکه‌ی طبقه‌بندی‌شده (08) | همون `cv` برای همه‌ی مدل‌ها = مقایسه‌ی منصفانه |
| ✅ `cross_val_score(model, X_train, y_train, cv=cv, scoring="roc_auc")` | اعتبارسنجی متقاطع (08) ⚠️ پیش‌فرضش Accuracy هست، `scoring` بده | ارزیابی پایدارتر |
| ✅ `scores.mean()` / `scores.std()` | میانگین و پراکندگی AUCها (08) | پراکندگی کم = مدل پایدار |
| ✅ `GradientBoostingClassifier(n_estimators=200, learning_rate=0.05, max_depth=2)` | گرادیان بوستینگ (08) | درخت‌های کوچیک پشت سر هم |
| ✅ `model.feature_importances_` | اهمیت متغیرها در درخت و جنگل (07) ⚠️ **جهت** نداره | |

### SHAP — توضیح مدل (09)

```python
import shap
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `shap.maskers.Independent(X_train_sc, max_samples=3750)` | داده‌ی مرجع (09) ⚠️ پیش‌فرضش فقط **۱۰۰** ردیفه | حساب کردن مقدار پایه |
| ✅ `shap.LinearExplainer(model, background, feature_names=X.columns)` | توضیح‌دهنده‌ی مدل خطی (09) | رگرسیون لجستیک |
| ✅ `shap_values = explainer(X_test_sc)` | سهم هر متغیر در هر وام (09) | واحدش **log-odds** هست، نه درصد |
| ✅ `explainer.expected_value` | مقدار پایه (09) | با داده‌ی استاندارد = عرض از مبدأ |
| ✅ `shap.plots.waterfall(shap_values[i])` | توضیح **یه** وام (09) | «چرا رد شدم؟» |
| ✅ `shap.plots.beeswarm(shap_values)` | **همه‌ی** وام‌ها (09) ⚠️ قرمز = مقدار زیاد متغیر | مدل در کل به چی حساسه؟ |
| ✅ `abs(shap_values.values).mean(axis=0)` | اهمیت هر متغیر (09) | مقایسه با ضرایب |
| ✅ `show=False` | نمودار رو نشون نده (09) | قبل از `plt.savefig` |

---

## 9. os — فایل و پوشه

```python
import os
```

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `os.makedirs(path, exist_ok=True)` | ساختن پوشه اگه وجود نداره (03) | قبل از `savefig` |
| 🔜 `os.listdir(path)` | لیست فایل‌های یه پوشه | |
| 🔜 `os.path.exists(path)` | فایل یا پوشه وجود داره؟ | |

**آدرس‌دهی:** `../` یعنی یه پوشه برو بالا · `../data/file.csv` از داخل `notebooks` به `data`

---

## 10. Jupyter و VS Code

| کار | روش |
|---|---|
| اجرای سلول | `Shift + Enter` |
| ذخیره ⚠️ | `Ctrl + S` (یا File ← Auto Save) |
| پیشنهاد اسم دستور و آرگومان | `Tab` |
| پیش‌نمایش Markdown | `Ctrl + Shift + V` |
| نصب کتابخونه از داخل نوت‌بوک | `%pip install name` |
| نمایش ندادن خروجی | `;` آخر خط |
| قابل‌بازتولید بودن | **Restart** ← **Run All** قبل از هر commit |

**قانون نوت‌بوک:** فقط **خط آخر** هر سلول نمایش داده می‌شه.

---

## 11. Git

| دستور | چی کار می‌کنه |
|---|---|
| `git clone <url>` | آوردن ریپو روی سیستم |
| `git status` | چه فایل‌هایی تغییر کردن؟ |
| `git add .` | آماده کردن همه‌ی تغییرات |
| `git commit -m "message"` | ثبت یه «عکس» از پروژه |
| `git push` | فرستادن به GitHub |
| ✅ `git pull` | گرفتن تغییرات از GitHub |
| 🔜 `git log --oneline` | تاریخچه‌ی commit‌ها |
| `git config --global user.name / user.email` | معرفی خودت به Git (یه بار) |

**ترفند ترمینال:** کلید `↑` دستورهای قبلی رو برمی‌گردونه.

---

## 12. Streamlit — داشبورد

```python
import streamlit as st
```

**اجرا (توی Anaconda Prompt، از پوشه‌ی اصلی پروژه):** `streamlit run app.py` · **خاموش کردن:** `Ctrl + C`

| دستور | چی کار می‌کنه | کجا به کار میاد |
|---|---|---|
| ✅ `st.set_page_config(page_title=, page_icon=)` | اسم و آیکون تب مرورگر | اول فایل |
| ✅ `st.title()` / `st.subheader()` | تیتر بزرگ / تیتر کوچیک | |
| ✅ `st.write()` / `st.caption()` | متن معمولی / متن ریز | |
| ✅ `st.metric("label", value)` | کارت عدد | احتمال نکول، AUC |
| ✅ `left, right = st.columns(2)` | دو ستون کنار هم | `left.metric(...)` |
| ✅ `st.sidebar.slider("label", min, max, start, step=10)` | دستگیره‌ی کشیدنی | سن، امتیاز |
| ✅ `st.sidebar.number_input("label", min, max, start)` | کادر عدد ⚠️ همه اعشاری یا همه صحیح | درآمد، مبلغ وام |
| ✅ `st.sidebar.selectbox("label", [...], index=0)` | لیست کشویی | وثیقه، بخش |
| ✅ `st.success()` / `st.warning()` / `st.error()` | کادر سبز / زرد / قرمز | چراغ ریسک |
| ✅ `st.pyplot(fig)` | نمایش نمودار matplotlib | به جای `plt.show()` |
| ✅ `@st.cache_resource` | تابع رو یه بار اجرا کن و نتیجه رو نگه دار | آموزش مدل |
| ✅ `df.reindex(columns=X_train.columns, fill_value=0)` | هم‌شکل کردن با ستون‌های آموزش | مشتری جدید ⚠️ بدون `drop_first` |

**`requirements.txt`:** لیست کتابخونه‌های پروژه · نصب همه با هم: `pip install -r requirements.txt`