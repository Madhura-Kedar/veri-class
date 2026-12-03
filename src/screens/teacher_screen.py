import streamlit as st
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
from src.database.db import check_teacher_exists, create_teacher, login_teacher

def teacher_screen():

    style_background_dashboard()
    style_base_layout()
    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif "teacher_screen_type" not in st.session_state or st.session_state["teacher_screen_type"] == "login":
        teacher_screen_login()
    elif st.session_state["teacher_screen_type"] == "register":
        teacher_screen_register()
        
def teacher_dashboard():
    teacher_data = st.session_state.teacher_data
    st.header(f"""Welcome, {teacher_data['name']}!""")


def teacher_login(username,password):
    if not username or not password:
        return False
    teacher= login_teacher(username,password)

    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True
    return False

def teacher_screen_login():
    c1,c2= st.columns(2,vertical_alignment="center",gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home ", type="secondary", key="teacher_login_back",shortcut="control+backspace"):
            st.session_state["teacher_screen_type"] = None
            st.rerun()
    
    st.header("Login using password", text_alignment="center")
    st.space()
    st.space()
    teacher_username = st.text_input("Enter your username", placeholder="@ananya")
    teacher_password = st.text_input("Enter your password", placeholder="Password", type="password")

    st.divider()

    btnc1, btnc2 = st.columns(2)
    with btnc1:
        if st.button("Login", icon=":material/passkey:", shortcut="control+enter", width="stretch"):

            teacher = teacher_login(teacher_username, teacher_password)

            if teacher:
                st.session_state["teacher_logged_in"] = True
                st.session_state["teacher"] = teacher

                st.toast("Welcome back!", icon="👋")

                import time
                time.sleep(1)
                st.rerun()

            else:
                st.error("Invalid username or password. Please try again.")
    with btnc2:
        if st.button("Register",icon=":material/passkey:",width = "stretch",type="primary"):
            st.session_state["teacher_screen_type"] = "register"
            st.rerun()



def register_teacher(teacher_username, teacher_name, teacher_password, teacher_password_confirm):
    if not teacher_username or not teacher_name or not teacher_password or not teacher_password_confirm:
        return False, "Please fill in all the fields."

    if check_teacher_exists(teacher_username):
        return False, "Username already exists. Please choose a different username."
    if teacher_password != teacher_password_confirm:
        return False, "Passwords do not match. Please try again."

    try:
        create_teacher(teacher_username, teacher_name, teacher_password)
        return True, "Successfully registered! You can now log in."
    except Exception as e:
        return False, "Unexpected Error!"

def teacher_screen_register():
    c1,c2= st.columns(2,vertical_alignment="center",gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home ", type="secondary", key="teacher_register_back",shortcut="control+backspace"):
            st.session_state["teacher_screen_type"] = None
            st.rerun()
    
    st.header("Register your teacher profile")
    st.space()
    st.space()
    teacher_username = st.text_input("Enter your username", placeholder="@ananya")
    teacher_name= st.text_input("Enter your name", placeholder="Ananya Kumar")
    teacher_password = st.text_input("Enter your password", placeholder="Password", type="password")
    teacher_password_confirm = st.text_input("Confirm your password", placeholder="Password", type="password")

    st.divider()

    btnc1, btnc2 = st.columns(2)
    with btnc1:
        if st.button("Register",icon=":material/passkey:", shortcut="control+enter",width = "stretch"):
            success, message = register_teacher(teacher_username, teacher_name, teacher_password, teacher_password_confirm) # tuple 
            if success:
                st.success(message)
                import time
                time.sleep(2)
                st.session_state["teacher_screen_type"] = "login"
                st.rerun()
            else:
                st.error(message)


    with btnc2:
        if st.button("Login Instead",icon=":material/passkey:",width = "stretch",type="primary"):
            st.session_state["teacher_screen_type"] = "login"
            st.rerun()

