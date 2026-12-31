# Customer Churn & Revenue-at-Risk Prediction

An end-to-end customer analytics and machine learning project using the **IBM Telco Customer Churn** dataset. The project combines Python, MySQL, Power BI, and Streamlit to analyse historical churn, estimate customer churn probabilities, and quantify monthly recurring revenue exposure.

> **Scope note:** This is a portfolio project built on a historical customer snapshot. Model predictions are estimates, not guarantees. Revenue at risk is probability-weighted exposure, not confirmed future revenue loss.

## 1. Business Problem

Telecommunications businesses can lose recurring revenue when customers discontinue their subscriptions. This project explores historical churn patterns and builds a machine learning workflow to identify customers who may be at risk, helping a business prioritize retention attention.

The project addresses two questions:

1. Which customer segments and service characteristics are associated with historical churn?
2. Which customers may be at risk of churning, and how much monthly revenue is exposed to that risk?

## 2. Objectives

- Clean and prepare customer data using Python.
- Answer business questions using MySQL.
- Perform exploratory data analysis (EDA).
- Build, compare, evaluate, and tune classification models.
- Keep a holdout test set separate from model development.
- Generate customer-level churn probabilities and risk categories.
- Estimate probability-weighted monthly revenue exposure.
- Build historical and predictive Power BI dashboards.
- Deploy an interactive prediction interface using Streamlit.

## 3. Dataset

**Source:** IBM Telco Customer Churn dataset.

The original dataset contains approximately 7,043 customer records covering customer attributes, services, contracts, billing, and churn.

### Data split

| Dataset portion | Records | Purpose |
|---|---:|---|
| Development data (85%) | 5,986 | SQL/EDA and model development, validation, and tuning |
| Holdout test data (15%) | 1,057 | Final evaluation and demonstration predictions |
| **Total** | **7,043** | |

The predictive Power BI page reports on the **1,057-customer holdout scoring population**. Its figures should not be interpreted as results for the entire customer base.

### Important data decisions

- `CustomerID` is an identifier and is excluded from model features.
- `Churn Value` is the target, not a model input.
- `Churn Reason` is excluded from model features because it is recorded after churn and could introduce target leakage.
- `City` is excluded from model features because of its high cardinality.
- `CLTV` is excluded from the model feature set because its availability and calculation may incorporate information unavailable at prediction time.
- Values such as `No internet service` and `No phone service` are treated as meaningful categories.
- Blank `Total Charges` values were investigated in the context of zero-tenure customers rather than indiscriminately replaced.

The original dataset is not included in this repository. Obtain it from its original source and place it in the appropriate local data folder before reproducing the workflow. Do not publish data if its redistribution terms do not permit it.

## 4. End-to-End Workflow

### A. Data loading and cleaning — Python

- Inspected the raw dataset, columns, data types, missing values, duplicates, category values, and target distribution.
- Corrected data types and applied documented cleaning decisions.
- Preserved the raw source and created a separate cleaned dataset.
- Created the development and holdout test split.

**Tools:** Python, Pandas, NumPy, Jupyter Notebook.

### B. SQL business analysis — MySQL

Used the cleaned customer data to investigate business questions including:

- Churn rate by contract type.
- Churn patterns across customer tenure.
- Churn by payment method.
- Customer and billing patterns across service categories.
- Monthly charges and revenue exposure across churn segments.

**Tools:** MySQL, MySQL Workbench.

### C. Exploratory data analysis — Python

Performed univariate, bivariate, and multivariate analysis of numerical and categorical variables. Explored distributions, segment-level churn rates, relevant correlations, customer tenure, contract types, payment methods, services, monthly charges, and historical revenue exposure.

EDA and model-development analysis used the development population, not the untouched holdout test records. Observed associations are descriptive and do not establish causation.

**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn.

### D. Historical customer churn dashboard — Power BI

The first dashboard page presents descriptive analysis of observed customer churn, including customer and churn KPIs and segment-level patterns across contract, tenure, payment method, and services. This page describes historical data; it does not display model predictions.

### E. Machine learning — Python

The modelling workflow included:

1. Separating the target from predictors and excluding identifiers and leakage-prone fields.
2. Splitting development data into training and validation subsets.
3. Encoding categorical features and scaling numerical features.
4. Training and comparing classification models.
5. Evaluating models using multiple classification metrics rather than accuracy alone.
6. Experimenting with class-imbalance treatment.
7. Tuning candidate models using development data.
8. Selecting a candidate and setting a classification threshold using validation results.
9. Applying the finalized workflow to the untouched holdout test set.

The saved application artifacts use a **tuned XGBoost classifier** and its matching preprocessing artifacts. The saved classification threshold converts predicted probabilities into churn classifications.

**Tools:** Python, Pandas, NumPy, Scikit-learn, XGBoost, imbalanced-learn, Joblib.

> Final model performance metrics should be copied from the final evaluation output. Earlier notebook iterations may have different results, so no unverified metric is quoted here.

### F. Predictive churn and revenue-at-risk dashboard — Power BI

The second dashboard page presents model outputs for the 1,057-customer holdout scoring population.

**Headline KPIs shown:**

| KPI | Displayed value |
|---|---:|
| Customers scored | 1,057 |
| Predicted churners | 311 |
| Predicted churn rate | 29.42% |
| Expected monthly revenue at risk | approximately $21,007 |

**Visuals:**

- Customer risk distribution.
- Predicted churn by contract type.
- Predicted churn by tenure group.
- Expected monthly revenue at risk by contract.
- Highest-risk customer table.

**Slicers:** Contract, Internet Service, Payment Method, and Tenure Group.

The predicted churn rate is predicted churners divided by customers scored. Revenue at risk is calculated using probability-weighted monthly charges.

### G. Streamlit prediction application

The Streamlit application loads the saved model and preprocessing artifacts, accepts customer attributes, and displays a churn probability and prediction outcome.

The `Total Charges` field is automatically calculated from tenure and monthly charges.

**Important limitation:** The application's calculated value is an approximation:

`Total Charges = Tenure Months × Monthly Charges`

Actual cumulative charges may differ because of plan changes, prorations, discounts, and other billing adjustments. Since the model was trained using historical `Total Charges`, this approximation may affect predictions. Use actual cumulative billing values when available.

**Live application:** (https://customer-churn-revenue-at-risk-xufzmx5rxwkxblxibwie8c.streamlit.app/)

## 5. Revenue-at-Risk Definition

The project uses probability-weighted monthly revenue exposure:

\[
\text{Expected Monthly Revenue at Risk}
=
\sum_{i=1}^{n}
\left(
P(\text{Churn}_i=1)\times \text{Monthly Charges}_i
\right)
\]

For each scored customer, predicted churn probability is multiplied by that customer's monthly charges. The customer-level estimates are then summed across the selected scoring population.

This is an **expected exposure estimate**, not guaranteed lost revenue, realized savings, or a forecast of actual future churn. Monthly charges are used as a proxy for recurring revenue.

## 6. Repository Structure

The following is a recommended structure. Adjust file names and folders to match the files actually uploaded.

```text
Customer-Churn-Revenue-at-Risk/
├── data/
│   ├── raw/                         # Original dataset (not committed)
│   └── processed/                   # Cleaned data and prediction export
├── notebooks/
│   ├── 01_Data_Loading_and_Cleaning.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   └── customer_churn_machine_learning_workflow.ipynb
├── sql/
│   └── Customer_Churn_Business_Queries.sql
├── powerbi/
│   └── Customer_Churn_and_Revenue_at_Risk_Dashboard.pbip
├── app/
│   └── app.py
├── models/
│   ├── final_customer_churn_model.pkl
│   ├── customer_churn_onehot_encoder.pkl
│   ├── customer_churn_scaler.pkl
│   ├── final_churn_threshold.pkl
│   └── binary_columns_for_mapping.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

Only include files that are actually present. Do not upload credentials, local environment folders, temporary files, or restricted data.

## 7. Run the Streamlit Application Locally

### Prerequisites

- Python installed.
- Git installed.
- `app.py` and all five model/preprocessing `.pkl` files available in the locations expected by the application.

### Setup

Clone the repository:

```bash
git clone https://github.com/Danyaal-Hozefa/customer-churn-revenue-at-risk.git
cd customer-churn-revenue-at-risk
```

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 8. Model and Application Artifacts

| Artifact | Purpose |
|---|---|
| `final_customer_churn_model.pkl` | Trained classification model |
| `customer_churn_onehot_encoder.pkl` | Categorical feature encoding |
| `customer_churn_scaler.pkl` | Numerical feature scaling |
| `final_churn_threshold.pkl` | Classification threshold |
| `binary_columns_for_mapping.pkl` | Binary yes/no column mapping configuration |

Keep these artifacts versioned together. Replacing the model without its matching preprocessing objects or threshold can cause inconsistent predictions.

## 9. Limitations and Responsible Interpretation

- The dataset is a historical snapshot, not a longitudinal record of customer behaviour.
- Predictions are estimated probabilities, not certain outcomes.
- The predictive dashboard summarizes a 1,057-customer holdout population and should not automatically be generalized to all current customers.
- Revenue at risk is probability-weighted monthly exposure, not guaranteed revenue loss.
- The Streamlit app's calculated `Total Charges` is an approximation and may differ from actual billing history.
- Risk categories and the classification threshold are project-specific, not universal definitions.
- Descriptive relationships do not establish causation.
- No claim is made that this project has reduced churn or generated realized revenue savings.
- Production use would require validation on current customer data, monitoring, operational controls, and periodic model review.

## 10. Technology Stack

| Area | Technologies |
|---|---|
| Programming and analysis | Python |
| Data manipulation | Pandas, NumPy |
| Visualization and EDA | Matplotlib, Seaborn |
| Database and querying | MySQL, SQL |
| Machine learning | Scikit-learn, XGBoost, imbalanced-learn |
| Model persistence | Joblib |
| Business intelligence | Power BI, DAX, Power Query |
| Application | Streamlit |
| Version control | Git, GitHub |

## 11. Author

**Danyaal Hozefa**

GitHub: [Danyaal-Hozefa](https://github.com/Danyaal-Hozefa)

---

*Developed as an end-to-end data analytics and machine learning portfolio project.*
