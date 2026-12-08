
import streamlit as st
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen
from src.screens.home_screen import home_screen
from src.components.dialog_auto_enroll import auto_enroll_dialog


def main():
    st.set_page_config(
        page_title= 'VeriClass - Making Attendance faster using AI',
        page_icon='https://i.ibb.co/Zpy5thxC/logo.png'
    )
    # Initialize session state
    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None

    # Get subject code from URL
    join_code = st.query_params.get("joincode")

    # If QR code is scanned, open student login
    if join_code and not st.session_state.get("is_logged_in") and not st.session_state.get("back_to_home"):
        st.session_state["login_type"] = "student"

    # Navigate to respective screen
    match st.session_state["login_type"]:

        case "teacher":
            teacher_screen()

        case "student":
            student_screen()

        case None:
            home_screen()

    # Show auto enrollment dialog after student login
    if (
        join_code
        and st.session_state.get("is_logged_in")
        and st.session_state.get("user_role") == "student"
    ):
        auto_enroll_dialog(join_code)


main()
