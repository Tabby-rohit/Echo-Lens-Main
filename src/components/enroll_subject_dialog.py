import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student
import time
@st.dialog("enroll subject")
def enroll_dialog():
    st.write("provide your subject code given by your teacher ")
    subject_code=st.text_input("enter subject code ", placeholder="CS1001")
    if st.button("Enroll to subject"):
        if subject_code:
            res=supabase.table("subjects").select("subject_id,name,subject_code").eq("subject_code",subject_code).execute()
            if res.data:
                subject=res.data[0]
                student=st.session_state.student_data["student_id"]
                check=supabase.table("subject_students").select("*").eq("subject_id",subject["subject_id"]).eq("student_id",student).execute()
                if check.data:
                    st.error("you are already enrolled")
                else:
                    enroll_student(student,subject["subject_id"])
                    st.success("enrolled successfully")
                    time.sleep(1)
                    st.rerun()
            else:
                st.error("subject not found")
        else:
            st.error("please enter subject code")    