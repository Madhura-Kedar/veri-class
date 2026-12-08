import streamlit as st
from src.components.header import header_home
from src.ui.base_layout import style_background_home, style_background_dashboard, style_base_layout

def home_screen():
    header_home()  # Call the header function from components/header.py
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2)
    with col1:
        st.header("I'm a Student")
        st.image("https://i.ibb.co/QvLdt92r/student.png", width=148)
        if st.button("Student Portal", type="primary", icon=":material/arrow_outward:", icon_position="right"):
            st.session_state['login_type'] = 'student'
            st.rerun()
      
    with col2:
        st.header("I'm a Teacher")
        st.image("https://i.ibb.co/Q3PN9S0c/teacher.png", width=145)
        if st.button("Teacher Portal", type="primary",icon=":material/arrow_outward:", icon_position="right"):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

            