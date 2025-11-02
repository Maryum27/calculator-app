import streamlit as st

# ------------------------------
# Simple Calculator App
# ------------------------------

st.set_page_config(page_title="Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Simple Calculator")

# Input fields for numbers
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("Enter first number:", format="%f")
with col2:
    num2 = st.number_input("Enter second number:", format="%f")

# Dropdown for operation
operation = st.selectbox(
    "Select an operation:",
    ("Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)")
)

# Calculate button
if st.button("Calculate"):
    if operation == "Addition (+)":
        result = num1 + num2
        st.success(f"✅ Result: {num1} + {num2} = {result}")
    elif operation == "Subtraction (-)":
        result = num1 - num2
        st.success(f"✅ Result: {num1} - {num2} = {result}")
    elif operation == "Multiplication (×)":
        result = num1 * num2
        st.success(f"✅ Result: {num1} × {num2} = {result}")
    elif operation == "Division (÷)":
        if num2 != 0:
            result = num1 / num2
            st.success(f"✅ Result: {num1} ÷ {num2} = {result}")
        else:
            st.error("🚫 Cannot divide by zero!")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")
