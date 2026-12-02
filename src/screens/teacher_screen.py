import streamlit as st
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard

def teacher_screen():

    style_background_dashboard()
    style_base_layout()

    if "teacher_screen_type" not in st.session_state or st.session_state["teacher_screen_type"] == "login":
        teacher_screen_login()
    elif st.session_state["teacher_screen_type"] == "register":
        teacher_screen_register()
        

def teacher_screen_login():
    c1,c2= st.columns(2,vertical_alignment="center",gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home ", type="secondary", key="teacher_login_back",shortcut="control+backspace"):
            st.session_state["login_type"] = None
            st.rerun()
    
    st.header("Login using password", text_alignment="center")
    st.space()
    st.space()
    teacher_username = st.text_input("Enter your username", placeholder="@madhura")
    teacher_password = st.text_input("Enter your password", placeholder="Password", type="password")

    st.divider()

    btnc1, btnc2 = st.columns(2)
    with btnc1:
        st.button("Login",icon=":material/passkey:", shortcut="control+enter",width = "stretch")
    with btnc2:
        if st.button("Register",icon=":material/passkey:",width = "stretch",type="primary"):
            st.session_state["teacher_screen_type"] = "register"
            st.rerun()




def teacher_screen_register():
    c1,c2= st.columns(2,vertical_alignment="center",gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home ", type="secondary", key="teacher_register_back",shortcut="control+backspace"):
            st.session_state["login_type"] = None
            st.rerun()
    
    st.header("Register your teacher profile")
    st.space()
    st.space()
    teacher_username = st.text_input("Enter your username", placeholder="@madhura")
    teacher_name= st.text_input("Enter your name", placeholder="Madhura Kedar")
    teacher_password = st.text_input("Enter your password", placeholder="Password", type="password")
    teacher_password_confirm = st.text_input("Confirm your password", placeholder="Password", type="password")

    st.divider()

    btnc1, btnc2 = st.columns(2)
    with btnc1:
        st.button("Register",icon=":material/passkey:", shortcut="control+enter",width = "stretch")
    with btnc2:
        if st.button("Login Instead",icon=":material/passkey:",width = "stretch",type="primary"):
            st.session_state["teacher_screen_type"] = "login"
            st.rerun()

