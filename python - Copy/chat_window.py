import streamlit as st

st.title("Chat window")

with st.chat_message("assistant"):
    st.markdown("Hello,I am AI Assistant")

with st.chat_message("human"):
    st.markdown("Hii,I am planning a Dubai trip")

message = st.chat_input("Enter your message")

if message:
    with st.chat_message("human"):
        st.markdown(message)

