import streamlit as st
st.title("Create an acount")
st.write("Join Pizzahub")

with st.form("signup_form"):
    st.write("Personal Information")
    col1 , col2 = st.columns(2)
    with col1 :
        name = st.text_input"Full name"
        email = st.text_input"Email",placeholder"example@gmail.com"
    with col2 :
        phone = st.text_input"Phone number"
        password = st.text_input"password",type="password"
    