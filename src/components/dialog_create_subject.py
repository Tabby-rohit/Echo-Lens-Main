import streamlit as st
from src.database.db import create_subject
@st.dialog("create New Subject")
def create_subject_dialog(teacher_id):
    st.write("enter the details of subjects")
    sub_code=st.text_input("subject code",placeholder="it2001")
    sub_name=st.text_input("subject name",placeholder="Data Struct in c++")
    sub_section=st.text_input("section",placeholder="B")
    sub_teacher=teacher_id



    if st.button("create subject",type="primary"):
        if sub_code and sub_name and sub_section:
            try:
                create_subject(sub_code,sub_name,sub_section,sub_teacher)
                st.toast("subject created succesfully ")
                st.rerun()
            except Exception as e:
                st.error(e)
        else:
            st.error("enter all values")            

