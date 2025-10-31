import streamlit as st

st.title("Мини-веб-сервис")
name = st.text_input("Введите ваше имя:")
if name:
    st.write(f"Привет, {name}!")
