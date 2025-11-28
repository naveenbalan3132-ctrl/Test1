import streamlit as st

st.set_page_config(page_title="Simple Interest Calculator")

st.title("Simple Interest Calculator")

st.write("Calculate simple interest using the formula: **SI = (P × R × T) / 100**")

# Inputs
principal = st.number_input("Principal Amount (P)", min_value=0.0, format="%.2f")
rate = st.number_input("Rate of Interest (R)", min_value=0.0, format="%.2f")
time = st.number_input("Time (T in years)", min_value=0.0, format="%.2f")

# Calculate interest
if st.button("Calculate"):
    si = (principal * rate * time) / 100
    st.success(f"Simple Interest: ₹{si:.2f}")
