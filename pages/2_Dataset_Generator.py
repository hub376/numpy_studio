import streamlit as st
import numpy as np
import pandas as pd
from utils.generators import generate_random_dataset
from utils.helpers import convert_df_to_csv

st.set_page_config(page_title="Dataset Generator", layout="wide")
st.title("🗄️ Dataset Generator")
st.write("Generate custom datasets using NumPy functions.")

with st.sidebar:
    st.header("Settings")
    dist_type = st.selectbox("Distribution / Type", ["Integer", "Float", "Normal", "Zeros", "Ones", "Identity"])
    rows = st.number_input("Rows", min_value=1, max_value=10000, value=100)
    cols = st.number_input("Columns", min_value=1, max_value=100, value=5)
    
    low = st.number_input("Minimum Value (where applicable)", value=0)
    high = st.number_input("Maximum Value (where applicable)", value=100)
    seed = st.number_input("Random Seed", value=42)

np.random.seed(seed)
data = generate_random_dataset(dist_type, rows, cols, low, high)
df = pd.DataFrame(data, columns=[f"Col_{i+1}" for i in range(cols)])

st.subheader("Generated Dataset")
st.dataframe(df, use_container_width=True)

st.subheader("Dataset Statistics")
stats = pd.DataFrame({
    "Mean": np.mean(data, axis=0),
    "Median": np.median(data, axis=0),
    "Std Dev": np.std(data, axis=0),
    "Min": np.min(data, axis=0),
    "Max": np.max(data, axis=0)
}, index=df.columns)
st.dataframe(stats.T, use_container_width=True)

csv = convert_df_to_csv(df)
st.download_button("Download CSV", data=csv, file_name="numpy_dataset.csv", mime="text/csv")
