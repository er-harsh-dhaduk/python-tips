import streamlit as st

st.title("Welcome to Striplit!")
name = st.text_input("Enter your name")


if st.button("Greet Me") and name:
    st.write(f"Hi {name} hope you are doing well!")