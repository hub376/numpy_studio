import streamlit as st
from utils.styling import apply_custom_css

# App Configuration
st.set_page_config(
    page_title="NumPy Studio | Interactive Platform",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Styling
apply_custom_css()

# Welcome Screen (Navigation is handled by Streamlit's native 'pages/' folder)
st.title("🔢 Welcome to NumPy Studio")
st.markdown("### Interactive NumPy Learning & Visualization Platform")
st.markdown("👈 **Please select a module from the sidebar to get started!**")

st.info("NumPy Studio is a comprehensive suite for generating, analyzing, and visualizing data using Python's fundamental package for scientific computing.")
