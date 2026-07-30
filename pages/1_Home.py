import streamlit as st
from utils.styling import apply_custom_css

st.set_page_config(page_title="Home | NumPy Studio", layout="wide", page_icon="🏠")
apply_custom_css()

st.markdown("<h1 style='text-align: center; color: #4F8BF9;'>NumPy Studio</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>The Ultimate Interactive NumPy Learning Platform</h3>", unsafe_allow_html=True)

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('''<div class="glass-card">
        <h3>🚀 What is NumPy?</h3>
        <p>NumPy (Numerical Python) is the open-source fundamental package for scientific computing in Python. It provides multi-dimensional array objects and a collection of routines for processing those arrays.</p>
    </div>''', unsafe_allow_html=True)
with col2:
    st.markdown('''<div class="glass-card">
        <h3>⚡ Why NumPy?</h3>
        <p>It is fast, memory-efficient, and provides powerful mathematical operations. It forms the foundation for data science libraries like Pandas, SciPy, Scikit-Learn, and TensorFlow.</p>
    </div>''', unsafe_allow_html=True)
with col3:
    st.markdown('''<div class="glass-card">
        <h3>📊 Applications</h3>
        <p>Machine Learning, Data Analysis, Image Processing, Signal Processing, Scientific Simulations, and robust 3D Visualizations.</p>
    </div>''', unsafe_allow_html=True)

st.divider()
st.subheader("Platform Statistics")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Interactive Modules", "15+")
c2.metric("NumPy Functions Covered", "50+")
c3.metric("Chart Types", "10+")
c4.metric("Mini Projects", "8")
