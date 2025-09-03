import streamlit as st

# Title of the app
st.title("🧮 Simple Calculator")

# Input numbers
a = st.number_input("Enter first number", value=0.0)
b = st.number_input("Enter second number", value=0.0)

# Select operation
operation = st.radio("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])

# Perform calculation
if st.button("Calculate"):
    if operation == "Add":
        st.success(f"Result: {a} + {b} = {a + b}")
    elif operation == "Subtract":
        st.success(f"Result: {a} - {b} = {a - b}")
    elif operation == "Multiply":
        st.success(f"Result: {a} × {b} = {a * b}")
    elif operation == "Divide":
        if b != 0:
            st.success(f"Result: {a} ÷ {b} = {a / b}")
        else:
            st.error("Error: Cannot divide by zero ❌")
