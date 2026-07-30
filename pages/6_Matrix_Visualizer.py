import streamlit as st
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Matrix Visualizer", layout="wide")
st.title("🔲 Matrix Visualizer")

size = st.slider("Matrix Size", 3, 50, 10)
matrix_type = st.selectbox("Type", ["Random Integers", "Gradient", "Checkerboard"])

if matrix_type == "Random Integers":
    mat = np.random.randint(0, 100, (size, size))
elif matrix_type == "Gradient":
    mat = np.linspace(0, 1, size).reshape(-1, 1) + np.linspace(0, 1, size)
elif matrix_type == "Checkerboard":
    mat = np.indices((size, size)).sum(axis=0) % 2

st.subheader("Heatmap Visualization")
fig = px.imshow(mat, text_auto=True if size <=15 else False, color_continuous_scale="Viridis")
st.plotly_chart(fig, use_container_width=True)
