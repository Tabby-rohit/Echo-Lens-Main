import streamlit as st
from src.components.header import header_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_page():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown(
            '<span style="display:inline-block; background:#ECFEFF; color:#0E7490; border:1.5px solid #67E8F9; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:700; margin-bottom:8px;">🎓 Face ID + Voice</span>',
            unsafe_allow_html=True,
        )
        st.header("I'm Student")
        st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=120)
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'student'
            st.rerun()

    with col2:
        st.markdown(
            '<span style="display:inline-block; background:#FDF2F8; color:#BE185D; border:1.5px solid #F9A8D4; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:700; margin-bottom:8px;">⚡ Smart Roll Call</span>',
            unsafe_allow_html=True,
        )
        st.header("I'm Teacher")
        st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=145)
        if st.button('Teacher Portal', type='secondary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()
