import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Nassau Candy Shipping Analysis",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Nassau Candy Shipping Analysis")

try:
    df = pd.read_csv("nassau_candy_final.csv")

    st.success("Dataset loaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.write("Dataset Shape:", df.shape)

except Exception as e:
    st.error("Dataset loading failed!")
    st.exception(e)