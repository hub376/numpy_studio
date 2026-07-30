import streamlit as st
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Pixel Animals")
st.title("🐾 Pixel Animals")
st.write("Simple NumPy matrix representations of animals.")

animals = {
    "Cat": [
        [1,0,0,0,1],
        [1,1,1,1,1],
        [1,0,1,0,1],
        [1,1,1,1,1],
        [0,1,1,1,0]
    ],
    "Dog": [
        [0,1,1,1,0],
        [1,1,0,1,1],
        [1,1,1,1,1],
        [0,1,1,1,0],
        [0,1,0,1,0]
    ],
    "Fish": [
        [0,0,1,0,0],
        [0,1,1,1,1],
        [1,1,1,1,1],
        [0,1,1,1,1],
        [0,0,1,0,0]
    ]
}

animal = st.selectbox("Select Animal", list(animals.keys()))
arr = np.array(animals[animal])

fig = px.imshow(arr, color_continuous_scale="Greens")
fig.update_xaxes(showticklabels=False)
fig.update_yaxes(showticklabels=False)
st.plotly_chart(fig)
