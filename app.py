# ==========================================================
# Rental Real Estate Calculator Dashboard
# ==========================================================

import streamlit as st

# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title="Rental Real Estate Calculator",
    layout="wide"
)

# ----------------------------------------------------------
# Clear Cache Button
# ----------------------------------------------------------

if st.sidebar.button("Clear Cache"):
    st.cache_data.clear()
    st.success("Cache Cleared!")

# ----------------------------------------------------------
# Custom CSS
# ----------------------------------------------------------

st.markdown("""
<style>

h1 {
    font-size: 48px !important;
    font-weight: bold;
}

.result-text {
    font-size: 28px;
    margin-bottom: 18px;
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------
# Sidebar Sliders
# ----------------------------------------------------------

st.sidebar.header("Input Parameters")

house_price = st.sidebar.slider(
    "House Price",
    min_value=200000,
    max_value=2000000,
    value=500000,
    step=5000
)

monthly_rent = st.sidebar.slider(
    "Monthly Rent",
    min_value=1000,
    max_value=10000,
    value=3000,
    step=100
)

down_payment = st.sidebar.slider(
    "Down Payment",
    min_value=40000,
    max_value=400000,
    value=100000,
    step=5000
)

loan_term_years = st.sidebar.slider(
    "Loan Term in Years",
    min_value=1,
    max_value=30,
    value=30,
    step=1
)

annual_interest = st.sidebar.slider(
    "Annual Interest (%)",
    min_value=0.0,
    max_value=10.0,
    value=1.00,
    step=0.01,
    format="%.2f"
)

monthly_taxes = st.sidebar.slider(
    "Monthly Taxes",
    min_value=0,
    max_value=1000,
    value=250,
    step=50
)

# ----------------------------------------------------------
# Calculations
# ----------------------------------------------------------

# Principle
principle = house_price - down_payment

# Down Payment Percentage
down_payment_percent = (
    down_payment / house_price
) * 100

# Monthly Rent-To-Value
rent_to_value = (
    monthly_rent / house_price
) * 100

# Annual Gross Rental
annual_gross_rental = monthly_rent * 12

# ----------------------------------------------------------
# Exact Mortgage Formula
# ----------------------------------------------------------

# Step 1
monthly_rate = (
    annual_interest / 100
) / 12

# Step 2
add_one = 1 + monthly_rate

# Step 3
number_of_payments = loan_term_years * 12

# Step 4
power_value = (
    add_one ** (-number_of_payments)
)

# Step 5
subtract_value = (
    1 - power_value
)

# Step 6
division_result = (
    monthly_rate / subtract_value
)

# Step 7
monthly_mortgage = (
    division_result * principle
)

# Annual Profit
annual_profit = (
    annual_gross_rental -
    ((monthly_mortgage + monthly_taxes) * 12)
)

# ----------------------------------------------------------
# Dashboard Output
# ----------------------------------------------------------

st.title("Rental Real Estate Calculator")

st.markdown(
    f"<div class='result-text'>"
    f"House Price: ${house_price:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Down Payment ({down_payment_percent:.0f}%): "
    f"${down_payment:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Principle: ${principle:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Monthly Mortgage: "
    f"${monthly_mortgage:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Monthly Rent-To-Value: "
    f"{rent_to_value:.2f}%"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Annual Gross Rental: "
    f"${annual_gross_rental:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='result-text'>"
    f"Annual Profit: "
    f"${annual_profit:,.0f}"
    f"</div>",
    unsafe_allow_html=True
)