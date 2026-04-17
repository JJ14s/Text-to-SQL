import streamlit as st

def plot_data(df):
    if "status" in df.columns:
        st.bar_chart(df["status"].value_counts())