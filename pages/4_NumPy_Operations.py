import streamlit as st
import numpy as np

st.set_page_config(page_title="NumPy Operations", layout="wide")
st.title("🧮 NumPy Operations")

st.write("Perform universal functions (ufuncs) and linear algebra operations.")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Matrix A")
    a_input = st.text_area("Enter Matrix A", "[[1, 2], [3, 4]]", height=100)
with col2:
    st.subheader("Matrix B")
    b_input = st.text_area("Enter Matrix B", "[[5, 6], [7, 8]]", height=100)

import ast
try:
    A = np.array(ast.literal_eval(a_input))
    B = np.array(ast.literal_eval(b_input))
    
    st.write("### Choose Operation")
    op = st.selectbox("Operation", ["Addition (A + B)", "Subtraction (A - B)", "Multiplication (A * B)", 
                                    "Dot Product (A . B)", "Matrix Multiplication (A @ B)"])
    
    if op == "Addition (A + B)":
        res = np.add(A, B)
    elif op == "Subtraction (A - B)":
        res = np.subtract(A, B)
    elif op == "Multiplication (A * B)":
        res = np.multiply(A, B)
    elif op == "Dot Product (A . B)":
        res = np.dot(A, B)
    elif op == "Matrix Multiplication (A @ B)":
        res = np.matmul(A, B)
        
    st.success("Result:")
    st.code(repr(res), language="python")
    
except Exception as e:
    st.error(f"Error parsing matrices or performing operation: {e}")
