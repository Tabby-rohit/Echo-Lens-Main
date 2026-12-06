import streamlit as st
from src.database.config import supabase
from src.database.db import create_attendence_logs
import time
@st.dialog("Attendence Reports ")
def attendence_result_dialog(results,attendence_logs):
    st.write("please review before confirming")
    st.dataframe(results,hide_index=True,width="stretch")
    col1,col2=st.columns(2)
    with col1:
        if st.button("confirm"):
            try :
                create_attendence_logs(attendence_logs)
                st.toast("attendence taken")
                st.session_state.attendance_images=[]
                st.rerun()
            except Exception as e:
                st.error(e)
    with col2:
            if st.button("Discard"):
                st.session_state.attendance_images=[]
                st.rerun()