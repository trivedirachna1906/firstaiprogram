import streamlit as st
st.title("My First AI App")
user_input = st.text_input("Ask something")
if user_input:
    st.write("You asked:", user_input)