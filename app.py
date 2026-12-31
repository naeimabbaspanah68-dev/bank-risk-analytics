import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import shap
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
st.set_page_config(page_title="Loan Default Risk", page_icon="🏦")

@st.cache_resource
def train_model():
    loans = pd.read_csv("data/loans.csv")

    X = loans.drop(columns=["loan_id", "default"])
    X = pd.get_dummies(X, columns=["collateral", "sector"], drop_first=True)
    y = loans["default"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    scaler.fit(X_train)

    logreg = LogisticRegression(max_iter=1000)
    logreg.fit(scaler.transform(X_train), y_train)

    y_prob_logreg = logreg.predict_proba(scaler.transform(X_test))[:, 1]
    auc_logreg = roc_auc_score(y_test, y_prob_logreg)
    background = shap.maskers.Independent(scaler.transform(X_train), max_samples=3750)
    explainer = shap.LinearExplainer(logreg, background, feature_names=X_train.columns)
    return scaler, logreg, X_train, auc_logreg, explainer


scaler, logreg, X_train, auc_logreg, explainer = train_model()

st.title("Loan Default Risk Dashboard")
st.write("Enter a customer's details to see the default probability and the reasons behind it.")
st.sidebar.header("Customer details")
age = st.sidebar.slider("Age", 22, 65, 44)
monthly_income = st.sidebar.number_input("Monthly income", 40.0, 2000.0, 250.0)
loan_amount = st.sidebar.number_input("Loan amount", 250.0, 50000.0, 3800.0)
term_months = st.sidebar.selectbox("Loan term (months)", [12, 24, 36, 48, 60], index=2)
debt_to_income = st.sidebar.slider("Debt to income", 0.0, 0.95, 0.48)
credit_score = st.sidebar.slider("Credit score", 300, 850, 620, step=10)
years_employed = st.sidebar.slider("Years employed", 0, 40, 4)
collateral = st.sidebar.selectbox("Collateral", ["yes", "no"])
sector = st.sidebar.selectbox(
    "Sector", ["agriculture", "construction", "manufacturing", "services", "trade"]
)

customer = pd.DataFrame(
    {
        "age": [age],
        "monthly_income": [monthly_income],
        "loan_amount": [loan_amount],
        "term_months": [term_months],
        "debt_to_income": [debt_to_income],
        "credit_score": [credit_score],
        "years_employed": [years_employed],
        "collateral": [collateral],
        "sector": [sector],
    }
)
customer_X = pd.get_dummies(customer, columns=["collateral", "sector"])
customer_X = customer_X.reindex(columns=X_train.columns, fill_value=0)
customer_sc = scaler.transform(customer_X)

default_prob = logreg.predict_proba(customer_sc)[0, 1]
left, right = st.columns(2)
left.metric("Default probability", f"{default_prob:.1%}")
right.metric("Model test AUC", round(auc_logreg, 3))

if default_prob < 0.10:
    st.success("Low risk")
elif default_prob < 0.50:
    st.warning("Medium risk")
else:
    st.error("High risk")

customer_shap = explainer(customer_sc)
customer_shap.data = customer_X.astype(float).values

st.subheader("Why this score?")
fig = plt.figure()
shap.plots.waterfall(customer_shap[0], show=False)
st.pyplot(fig)
plt.close(fig)
st.caption("Red bars raise the risk, blue bars lower it. Synthetic data, for learning purposes only.")



