import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="3D Visualizer")
st.title("🧊 3D Visualizer")

plot_type = st.selectbox("3D Shape", ["Terrain / Peak", "Ripple / Wave", "Saddle"])

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)

if plot_type == "Terrain / Peak":
    Z = np.exp(-(X**2 + Y**2)/5) * 10
elif plot_type == "Ripple / Wave":
    R = np.sqrt(X**2 + Y**2)
    Z = np.sin(R)
elif plot_type == "Saddle":
    Z = X**2 - Y**2

fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y)])
fig.update_layout(title=f"3D {plot_type}", autosize=True, height=600)
st.plotly_chart(fig, use_container_width=True)
