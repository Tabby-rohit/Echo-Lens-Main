from pathlib import Path
import streamlit as st
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen 
from src.screens.home_page import home_page
from src.components.auto_enroll import auto_enroll

def main():
    icon_path = Path(__file__).resolve().parent / "src" / "assets" / "echolens_logo.svg"
    st.set_page_config(
        page_title="Echolens - AI Face & Voice Attendance",
        page_icon=str(icon_path),
    )
    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None

    match st.session_state["login_type"]:
        case "teacher":
            teacher_screen()
            
        case "student":
            student_screen()
        case None:
            home_page()
    join_code = st.query_params.get('join-code')
    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()
        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll(join_code) 
main()                     