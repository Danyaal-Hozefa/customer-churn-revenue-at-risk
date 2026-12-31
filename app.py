# ============================================================
# CUSTOMER CHURN & REVENUE-AT-RISK PREDICTION
# STREAMLIT APPLICATION
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# 2. LOAD TRAINED MODEL AND PREPROCESSING OBJECTS
# ============================================================

model = joblib.load("final_customer_churn_model.pkl")

encoder = joblib.load("customer_churn_onehot_encoder.pkl")

scaler = joblib.load("customer_churn_scaler.pkl")

threshold = float(joblib.load("final_churn_threshold.pkl"))

binary_columns = joblib.load("binary_columns_for_mapping.pkl")

# Retrieve the original training column names from saved objects
numerical_columns = list(scaler.feature_names_in_)

categorical_columns = list(encoder.feature_names_in_)

# ============================================================
# 3. APPLICATION TITLE
# ============================================================

st.title("Customer Churn & Revenue-at-Risk Prediction")

st.write(
    "Enter customer information to estimate the probability "
    "of churn and the associated monthly revenue exposure."
)

st.divider()

# ============================================================
# 4. CUSTOMER INPUT FORM
# ============================================================

st.header("Customer Information")


st.subheader("Personal Information")

col1, col2, col3 = st.columns(3)

with col1:
    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

with col2:
    senior_citizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

with col3:
    partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

dependents = st.selectbox(
    "Dependents",
    ["No", "Yes"]
)

st.divider()

st.subheader("Service Information")

col1, col2, col3 = st.columns(3)

with col1:
    phone_service = st.selectbox(
        "Phone Service",
        ["No", "Yes"]
    )

with col2:
    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["No", "No phone service", "Yes"]
    )

with col3:
    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

col1, col2, col3 = st.columns(3)

with col1:
    online_security = st.selectbox(
        "Online Security",
        ["No", "No internet service", "Yes"]
    )

with col2:
    online_backup = st.selectbox(
        "Online Backup",
        ["No", "No internet service", "Yes"]
    )

with col3:
    device_protection = st.selectbox(
        "Device Protection",
        ["No", "No internet service", "Yes"]
    )

col1, col2, col3 = st.columns(3)

with col1:
    tech_support = st.selectbox(
        "Tech Support",
        ["No", "No internet service", "Yes"]
    )

with col2:
    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No", "No internet service", "Yes"]
    )

with col3:
    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["No", "No internet service", "Yes"]
    )

st.divider()

st.subheader("Account and Payment Information")

col1, col2 = st.columns(2)

with col1:
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

with col2:
    payment_method = st.selectbox(
        "Payment Method",
        [
            "Bank transfer (automatic)",
            "Credit card (automatic)",
            "Electronic check",
            "Mailed check"
        ]
    )

paperless_billing = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

st.divider()

st.subheader("Financial and Tenure Information")

col1, col2, col3 = st.columns(3)

with col1:
    tenure_months = st.number_input(
        "Tenure Months",
        min_value=0,
        max_value=100,
        value=12
    )

with col2:
    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        max_value=1000.0,
        value=70.0,
        step=0.01,
        format="%.2f"
    )

# Total Charges is calculated automatically.
total_charges = tenure_months * monthly_charges

with col3:
    st.number_input(
        "Total Charges (Calculated)",
        min_value=0.0,
        value=float(total_charges),
        disabled=True,
        format="%.2f"
    )

submit = st.button(
    "Predict Customer Churn",
    use_container_width=True
)


# ============================================================
# 5. DATA PREPROCESSING AND PREDICTION
# ============================================================

if submit:

    # Create customer input DataFrame
    customer_data = pd.DataFrame([{

        "Gender": gender,
        "Senior Citizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "Phone Service": phone_service,
        "Multiple Lines": multiple_lines,
        "Internet Service": internet_service,
        "Online Security": online_security,
        "Online Backup": online_backup,
        "Device Protection": device_protection,
        "Tech Support": tech_support,
        "Streaming TV": streaming_tv,
        "Streaming Movies": streaming_movies,
        "Contract": contract,
        "Payment Method": payment_method,
        "Paperless Billing": paperless_billing,
        "Tenure Months": tenure_months,
        "Monthly Charges": monthly_charges,
        "Total Charges": total_charges

    }])

    # Map binary Yes/No columns
    for column in binary_columns:

        customer_data[column] = customer_data[column].map({
            "Yes": 1,
            "No": 0
        })

    # Scale numerical columns
    customer_scaled = scaler.transform(
        customer_data[numerical_columns]
    )

    customer_scaled = pd.DataFrame(
        customer_scaled,
        columns=numerical_columns
    )

    # One-hot encode categorical columns
    customer_encoded = encoder.transform(
        customer_data[categorical_columns]
    )

    customer_encoded = pd.DataFrame(
        customer_encoded,
        columns=encoder.get_feature_names_out(categorical_columns)
    )

    # Combine numerical and encoded columns
    customer_processed = pd.concat(
        [customer_scaled, customer_encoded],
        axis=1
    )

    # Match exact model feature order
    if hasattr(model, "feature_names_in_"):

        customer_processed = customer_processed.reindex(
            columns=model.feature_names_in_,
            fill_value=0
        )

    # Verify the number of features
    if customer_processed.shape[1] != model.n_features_in_:

        st.error("Processed feature count does not match the trained model.")

    else:

        # Generate churn probability
        churn_probability = model.predict_proba(
            customer_processed
        )[0][1]

        # Apply selected decision threshold
        churn_prediction = int(
            churn_probability >= threshold
        )

        # Calculate probability-weighted monthly revenue exposure
        revenue_at_risk = (
            churn_probability * monthly_charges
        )

        # ====================================================
        # 6. DISPLAY PREDICTION RESULTS
        # ====================================================

        st.divider()

        st.header("Prediction Results")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Churn Probability",
                f"{churn_probability:.2%}"
            )

        with col2:

            if churn_prediction == 1:

                st.metric(
                    "Churn Prediction",
                    "Likely to Churn"
                )

            else:

                st.metric(
                    "Churn Prediction",
                    "Likely to Stay"
                )

        with col3:

            st.metric(
                "Estimated Monthly Revenue at Risk",
                f"${revenue_at_risk:,.2f}"
            )

        # ====================================================
        # 7. RISK INTERPRETATION
        # ====================================================

        st.subheader("Risk Assessment")

        if churn_prediction == 1:

            st.error(
                "This customer is classified as likely to churn "
                "based on the selected probability threshold."
            )

        else:

            st.success(
                "This customer is classified as likely to stay "
                "based on the selected probability threshold."
            )

        st.write(
            f"Selected model threshold: {threshold:.2f}"
        )

        st.info(
            "Revenue at risk is calculated as churn probability "
            "multiplied by monthly charges. It represents estimated "
            "monthly revenue exposure, not guaranteed revenue loss."
        )