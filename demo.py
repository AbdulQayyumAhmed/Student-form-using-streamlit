import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Form", layout="centered")
st.title("Student Form")
st.write("Write your name and marks.")

# Define function to calculate percentage
def std_percent(marks):
    return (sum(marks) / 300) * 100

# Create the form
with st.form("Marks Table"):
    name = st.text_input("Enter Your Name", value="")
    python = st.number_input("Enter your Python marks (out of 100)", min_value=0, max_value=100)
    C = st.number_input("Enter your C marks (out of 100)", min_value=0, max_value=100)
    R = st.number_input("Enter your R marks (out of 100)", min_value=0, max_value=100)
    submit = st.form_submit_button("Submit")

if submit:
    marks = [python, C, R]
    percent = std_percent(marks)
    st.subheader(name)
    st.success(f"Hello {name}, your total percentage is {percent:.2f}%")

df = pd.DataFrame({"Subject": ["python", "C", "R"],
                   "marks": marks})

st.table(df)