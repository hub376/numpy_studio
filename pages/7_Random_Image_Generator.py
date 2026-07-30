import streamlit as st
import numpy as np
from PIL import Image

st.set_page_config(page_title="Random Image Generator", layout="wide")
st.title("🖼️ Random Image Generator")

img_type = st.selectbox("Image Style", ["Random Noise", "Horizontal Gradient", "Vertical Gradient", "Color Waves"])
width, height = st.slider("Width", 100, 1024, 500), st.slider("Height", 100, 1024, 500)

if img_type == "Random Noise":
    arr = np.random.randint(0, 255, (height, width, 3), dtype=np.uint8)
elif img_type == "Horizontal Gradient":
    grad = np.linspace(0, 255, width, dtype=np.uint8)
    arr = np.tile(grad, (height, 1))
    arr = np.stack([arr, arr, arr], axis=2) # Grayscale to RGB
elif img_type == "Vertical Gradient":
    grad = np.linspace(0, 255, height, dtype=np.uint8).reshape(-1, 1)
    arr = np.tile(grad, (1, width))
    arr = np.stack([arr, arr, arr], axis=2)
elif img_type == "Color Waves":
    X, Y = np.meshgrid(np.linspace(0, 5, width), np.linspace(0, 5, height))
    R = (np.sin(X) * 127 + 128).astype(np.uint8)
    G = (np.cos(Y) * 127 + 128).astype(np.uint8)
    B = (np.sin(X*Y) * 127 + 128).astype(np.uint8)
    arr = np.stack([R, G, B], axis=2)

img = Image.fromarray(arr)
st.image(img, caption=f"{img_type} ({width}x{height})", use_container_width=True)
