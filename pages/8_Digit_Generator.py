import streamlit as st
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Digit Generator")
st.title("🔢 Pixel Digit Generator")

digits = {
    0: [[1,1,1],[1,0,1],[1,0,1],[1,0,1],[1,1,1]],
    1: [[0,1,0],[1,1,0],[0,1,0],[0,1,0],[1,1,1]],
    2: [[1,1,1],[0,0,1],[1,1,1],[1,0,0],[1,1,1]],
    3: [[1,1,1],[0,0,1],[0,1,1],[0,0,1],[1,1,1]],
    4: [[1,0,1],[1,0,1],[1,1,1],[0,0,1],[0,0,1]],
    5: [[1,1,1],[1,0,0],[1,1,1],[0,0,1],[1,1,1]],
    6: [[1,1,1],[1,0,0],[1,1,1],[1,0,1],[1,1,1]],
    7: [[1,1,1],[0,0,1],[0,0,1],[0,1,0],[0,1,0]],
    8: [[1,1,1],[1,0,1],[1,1,1],[1,0,1],[1,1,1]],
    9: [[1,1,1],[1,0,1],[1,1,1],[0,0,1],[1,1,1]]
}

digit = st.selectbox("Select a digit to generate", list(range(10)))
arr = np.array(digits[digit])

fig = px.imshow(arr, color_continuous_scale="Blues")
st.plotly_chart(fig)
