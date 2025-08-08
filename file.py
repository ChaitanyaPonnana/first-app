import streamlit as st

# App Title
st.title("🎨 Simple Streamlit App")

# User Input
name = st.text_input("Enter your name:")
color = st.color_picker("Pick your favorite color:", "#00f900")

# Show results
if name:
    st.markdown(f"### 👋 Hello, **{name}**!")
    st.markdown(f"Your favorite color is:")
    st.markdown(f"<div style='width:100px;height:50px;background-color:{color};border:1px solid #000;'></div>", unsafe_allow_html=True)
