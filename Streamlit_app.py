import streamlit as st
import pandas as pd
import joblib

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="InsightCart",
    
    layout="centered"
)

# ---------------------------
# Load Model
# ---------------------------
model = joblib.load("../models/best_model.pkl")

# ---------------------------
# Mappings
# ---------------------------

customer_map = {
    "Member": 0,
    "Normal": 1
}

gender_map = {
    "Female": 0,
    "Male": 1
}

product_map = {
    "Electronic Accessories": 0,
    "Fashion Accessories": 1,
    "Food and Beverages": 2,
    "Health and Beauty": 3,
    "Home and Lifestyle": 4,
    "Sports and Travel": 5
}

payment_map = {
    "Cash": 0,
    "Credit Card": 1,
    "Ewallet": 2
}

# ---------------------------
# Header
# ---------------------------

st.markdown("""
<h1 style='text-align:center;color:#00E5FF;'>
InsightCart
</h1>

<h4 style='text-align:center;color:gray;'>
AI Powered Supermarket Demand Prediction
</h4>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------------------
# Input Form
# ---------------------------

st.subheader("Customer & Purchase Details")

col1, col2 = st.columns(2)

with col1:

    customer_type = st.selectbox(
        "Customer Type",
        list(customer_map.keys())
    )

    gender = st.selectbox(
        "Gender",
        list(gender_map.keys())
    )

    product_line = st.selectbox(
        "Product Line",
        list(product_map.keys())
    )

    payment = st.selectbox(
        "Payment Method",
        list(payment_map.keys())
    )

with col2:

    unit_price = st.number_input(
        "Unit Price",
        min_value=0.0,
        value=50.0
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=5
    )

    rating = st.slider(
        "Customer Rating",
        1.0,
        10.0,
        5.0
    )

    hour = st.slider(
        "Purchase Hour",
        0,
        23,
        12
    )

st.markdown("---")

col3, col4 = st.columns(2)

with col3:
    month = st.selectbox(
        "Month",
        list(range(1, 13))
    )

with col4:
    day = st.selectbox(
        "Day",
        list(range(1, 32))
    )

# ---------------------------
# Predict Button
# ---------------------------

if st.button(" Predict Demand"):

    input_data = pd.DataFrame({
        "Branch": [0],        # hidden default
        "City": [0],          # hidden default
        "Customer type": [customer_map[customer_type]],
        "Gender": [gender_map[gender]],
        "Product line": [product_map[product_line]],
        "Unit price": [unit_price],
        "Quantity": [quantity],
        "Payment": [payment_map[payment]],
        "Rating": [rating],
        "Year": [2019],
        "Month": [month],
        "Day": [day],
        "Hour": [hour]
    })

    probabilities = model.predict_proba(input_data)[0]

    low_prob = probabilities[0] * 100
    high_prob = probabilities[1] * 100

    st.markdown("---")

    st.subheader("📊 Demand Prediction")

    st.metric(
        label="High Demand Probability",
        value=f"{high_prob:.2f}%"
    )

    st.progress(int(high_prob))

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "High Demand",
            f"{high_prob:.2f}%"
        )

    with col2:
        st.metric(
            "Low Demand",
            f"{low_prob:.2f}%"
        )

    st.markdown("---")

    if high_prob >= 75:
        st.success("🔥 Very High Demand Expected")

    elif high_prob >= 50:
        st.warning("⚡ Moderate Demand Expected")

    else:
        st.info("📦 Low Demand Expected")

# ---------------------------
# Footer
# ---------------------------

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;color:gray'>
Built with Streamlit & Machine Learning
</div>
""",
unsafe_allow_html=True
)