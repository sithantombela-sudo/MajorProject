import streamlit as st
st.title("FirstApp")
st.header("StreamlitAPP")
st.header("**********")
st.write("Text")
 
user_input = st.text_input("Enter a name","Stha")
age = st.slider("Select your age",0,90,20)
 
if st.button("Submit"):
    st.write("Button pressed")
 