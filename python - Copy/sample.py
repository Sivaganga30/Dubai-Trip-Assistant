import streamlit as st

st.title("Hello from upcode")

name=st.text_input("enter  your name:")

if st.button("say hello"):
    st.write(f"hello {name},welcome to upcode")