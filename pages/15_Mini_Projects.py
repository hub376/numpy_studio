import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Mini Projects")
st.title("🛠️ Mini Projects")

tab1, tab2, tab3 = st.tabs(["🎲 Dice Simulator", "🎫 Lottery Generator", "🌦️ Weather Data"])

with tab1:
    st.subheader("Dice Roll Simulator")
    n_dice = st.slider("Number of Dice", 1, 10, 2)
    if st.button("Roll Dice"):
        rolls = np.random.randint(1, 7, size=n_dice)
        st.write("Results:", rolls)
        st.write("Total:", np.sum(rolls))

with tab2:
    st.subheader("Lottery Number Generator")
    if st.button("Generate Ticket"):
        ticket = np.random.choice(range(1, 50), size=6, replace=False)
        ticket.sort()
        st.write("Your lucky numbers are:", ticket)

with tab3:
    st.subheader("Random Weather Generator")
    days = st.slider("Days", 7, 365, 30)
    temps = np.random.normal(loc=25, scale=5, size=days)
    rain = np.random.choice([0, 1], size=days, p=[0.7, 0.3]) * np.random.uniform(1, 20, size=days)
    
    df = pd.DataFrame({'Temperature (C)': temps.round(1), 'Rainfall (mm)': rain.round(1)})
    st.line_chart(df['Temperature (C)'])
    st.dataframe(df)
