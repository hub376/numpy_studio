import streamlit as st

def apply_custom_css():
    st.markdown('''
        <style>
        .stApp {
            background: linear-gradient(to bottom right, #0E1117, #1A1C24);
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 20px;
            transition: transform 0.3s ease;
        }
        .glass-card:hover {
            transform: translateY(-5px);
            border: 1px solid #4F8BF9;
        }
        h1, h2, h3 {
            font-family: 'Inter', sans-serif;
            color: #FAFAFA;
        }
        </style>
    ''', unsafe_allow_html=True)
