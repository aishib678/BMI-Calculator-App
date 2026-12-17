
import streamlit as st

# NVIDIA API Key from Streamlit Secrets
NVIDIA_API_KEY = st.secrets["NVIDIA_API_KEY"]

# catchy name
st.title("My First calculator")

# taking 2 numbers as input
a = st.number_input("Enter 1st number:")
b = st.number_input("Enter 2nd number:")

# adding 4 buttons for calculation
if st.button('+'):
    plus = a + b
    st.write(f" {a} + {b} = {plus}")

if st.button('-'):
    plus = a - b
    st.write(f" {a} - {b} = {plus}")

if st.button('*'):
    plus = a * b
    st.write(f" {a} * {b} = {plus}")

if st.button('/'):
    plus = a / b
    st.write(f" {a} / {b} = {plus}")