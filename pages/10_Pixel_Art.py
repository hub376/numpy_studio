import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Pixel Art Editor")
st.title("🎨 Pixel Art Editor")

size = st.radio("Canvas Size", [8, 16, 32], horizontal=True)

if 'canvas' not in st.session_state or st.session_state.canvas.shape[0] != size:
    st.session_state.canvas = np.zeros((size, size), dtype=int)

df = pd.DataFrame(st.session_state.canvas)
st.write("Edit the grid (enter 1 for color, 0 for empty):")

edited_df = st.data_editor(df, use_container_width=True)

st.session_state.canvas = edited_df.values

st.subheader("Preview")
fig = px.imshow(st.session_state.canvas, color_continuous_scale="Reds")
st.plotly_chart(fig)
