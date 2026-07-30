import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Plot Generator", layout="wide")
st.title("📈 Plot Generator")
st.write("Generate Plotly charts from NumPy arrays.")

chart_type = st.selectbox("Chart Type", ["Line Plot", "Scatter Plot", "Bar Chart", "Histogram", "Area Chart"])
n_points = st.slider("Number of Points", 10, 1000, 100)

np.random.seed(42)
x = np.arange(n_points)
y = np.cumsum(np.random.randn(n_points))
y2 = np.cumsum(np.random.randn(n_points))

df = pd.DataFrame({'X': x, 'Y1': y, 'Y2': y2})

if chart_type == "Line Plot":
    fig = px.line(df, x='X', y=['Y1', 'Y2'], title="Random Walk Line Plot")
elif chart_type == "Scatter Plot":
    fig = px.scatter(df, x='X', y='Y1', color='Y2', title="Scatter Plot")
elif chart_type == "Bar Chart":
    fig = px.bar(df[:50], x='X', y='Y1', title="Bar Chart (First 50 points)")
elif chart_type == "Histogram":
    fig = px.histogram(df, x='Y1', title="Histogram of Y1")
elif chart_type == "Area Chart":
    fig = px.area(df, x='X', y='Y1', title="Area Chart")

st.plotly_chart(fig, use_container_width=True)
