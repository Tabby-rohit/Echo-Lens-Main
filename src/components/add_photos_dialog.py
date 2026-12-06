import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student
import time
from PIL import Image
@st.dialog("Add or Capture Photo")
def add_photos_dialog():
    st.write("Add or capture your photo for attendence")
    if "photo_tab" not in st.session_state:
        st.session_state["photo_tab"]="camara"
    t1,t2=st.columns(2)
    with t1:
        type_camara="primary" if st.session_state.photo_tab=="camara" else "tertiary"
        if st.button("camara input",type=type_camara):
             st.session_state["photo_tab"]="camara"
    with t2:
            type_upload="primary" if st.session_state.photo_tab=="upload" else "tertiary"
            if st.button("upload photos",type=type_upload) :
                st.session_state["photo_tab"]="upload"   
    if st.session_state.photo_tab=="camara":
        camsht=st.camera_input("take a snapshot",key="attendence photo")
        if camsht:
            st.session_state.attendance_images.append(Image.open(camsht))
            st.toast("photo captured")
            st.rerun() 
    if st.session_state.photo_tab=="upload":
        files = st.file_uploader("uplod the photos",type=["jpg","png","jpeg"],accept_multiple_files=True,key="uploaded files")
        if files:
            for img in files:        
                    st.session_state.attendance_images.append(Image.open(img))
            st.toast("photos uploaded successfully")
            st.rerun() 
    st.divider()
    if st.button("done",type="primary",width="stretch"):
         st.rerun()
         