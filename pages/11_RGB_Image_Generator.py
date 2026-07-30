import streamlit as st
import numpy as np
from PIL import Image

st.title("🌈 RGB Image Generator")

red = st.slider("Red Channel Base", 0, 255, 100)
green = st.slider("Green Channel Base", 0, 255, 150)
blue = st.slider("Blue Channel Base", 0, 255, 200)

w, h = 400, 400
R = np.full((h, w), red, dtype=np.uint8)
G = np.full((h, w), green, dtype=np.uint8)
B = np.full((h, w), blue, dtype=np.uint8)

# Add some gradient noise
X, Y = np.meshgrid(np.linspace(0, 255, w), np.linspace(0, 255, h))
R = np.clip(R + X*0.5, 0, 255).astype(np.uint8)
B = np.clip(B + Y*0.5, 0, 255).astype(np.uint8)

arr = np.stack([R, G, B], axis=2)
st.image(Image.fromarray(arr), caption="Custom RGB Canvas", use_container_width=True)
