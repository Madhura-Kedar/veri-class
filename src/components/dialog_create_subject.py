import streamlit as st
from src.database.db import create_subject

@st.dialog("Create New Subject")
def create_subject_dialogue(teacher_id):
    st.write("Enter the details of new subject")
    sub_id = st.text_input("Subject Code", placeholder="C510")
    sub_name = st.text_input("Subject Name", placeholder="Maths")
    sub_section =st.text_input("Subject Section", placeholder="A")\

    if sub_id.strip() and sub_name.strip() and sub_section.strip():
        try:
            create_subject(sub_id, sub_name, sub_section, teacher_id)
            st.toast("Subject Created Successfully!")
            st.rerun()
        except Exception as e:
            st.error(f"Database Error: {e}")
    else:
        st.warning("Please fill all the fields")
