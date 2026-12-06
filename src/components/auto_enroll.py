import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student
import time
@st.dialog("auto enroll subject")
def auto_enroll(join_code):


    res=supabase.table("subjects").select("subject_id ","name").eq("subject_code",join_code).execute()
    if not res:
        st.error("subject not found")
        if st.button("close"):
            st.query_params.clear()
            st.rerun()
        return    
    else:  
        subject=res.data[0]
        student=st.session_state.student_data["student_id"]
        check=supabase.table("subject_students").select("*").eq("subject_id",subject["subject_id"]).eq("student_id",student).execute()
        if check.data:
            st.error("you are already enrolled")
            if st.button("Got it"):
                st.query_params.clear()
                st.rerun()
            return  
        st.markdown(f"would you like to enroll in **{subject["name"]}**?")
        col1,col2=st.columns(2) 
        with col1:
            if st.button("No",width="stretch"):
                st.query_params.clear()
                st.rerun()


        with col2:
            if st.button("Yes",width="stretch",type="primary"):
                
                enroll_student(student,subject["subject_id"])
                st.success("enrolled successfully")
                time.sleep(1)
                st.query_params.clear()
                st.rerun()

