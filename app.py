
import streamlit as st

def add_numbers(num1, num2):
    return num1 + num2

st.title("Addition Calculator")

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

if st.button("Add"):
    result = add_numbers(num1, num2)
    st.success(f"Result: {result}")
