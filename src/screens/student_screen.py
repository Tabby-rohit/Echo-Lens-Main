import streamlit as st
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
from src.pipelines.facepipline import pridict_attendence,train_classifier,get_face_embedings
from src.database.db import get_all_students,create_student,get_enrolled_subjects,get_attendence_logs,unenroll_student
from src.components.subject_card import subject_card
from src.pipelines.voicepipeline import get_embeddings
from PIL import Image
import time
import numpy as np
from src.components.enroll_subject_dialog import enroll_dialog
def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
       
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data 
            st.rerun()
    col1,col2 =st.columns(2)
    with col1:
            st.button("Manage subjects")
    with col2:
        if st.button("Enroll subjects",type='primary',width="stretch"):
            enroll_dialog()    

    st.divider()

    with st.spinner("loading your subjects ..."):
        subjects=get_enrolled_subjects(student_id) 
        logs=get_attendence_logs(student_id)
        stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total":0, "attended": 0}

        stats_map[sid]['total'] +=1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1


    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']


        stats = stats_map.get(sid,{"total":0, "attended": 0} )
        def unenroll_button():
                if st.button("Unenroll from this course", type='tertiary', width='stretch', icon=':material/delete_forever:',key=i):
                    unenroll_student(student_id, sid)
                    st.toast(f"Unenrolled from {sub['name']} successfully!")
                    st.rerun()

        with cols[i % 2]:

            subject_card(
                name = sub['name'],
                code =sub['subject_code'],
                section = sub['section'],
                stats = [
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )      

def student_screen():
    style_base_layout()
    style_background_dashboard()
    if "student_data" in st.session_state:
        student_dashboard()
        return    
    c1,c2=st.columns(2)
    with c1:
            header_dashboard()
    with c2:
            if st.button("Go back to home",shortcut="control+backspace"):
                st.session_state['login_type']=None 
                st.rerun()  
    
    st.header("Login Using FaceId",text_alignment="center") 
    show_reg=False
    img=st.camera_input("place your face in this")
    if img:
        imgg = np.array(Image.open(img).convert("RGB"))
        with st.spinner("AI is scanning"):
            
            detected_student, all_students, num_of_students = pridict_attendence(imgg)

            st.write("Faces detected:", num_of_students)
            st.write("Recognized students:", detected_student)

            if num_of_students == 0:
                st.error("No face detected. Please try again.")

            elif num_of_students > 1:
                st.error("Multiple faces detected. Show only one face.")

            elif not detected_student:
                st.error("Face detected, but no registered student matched.")
                show_reg = True

            else:
                student_id = list(detected_student.keys())[0]
                all_std = get_all_students()

                student = next(
                    (s for s in all_std if str(s.get("student_id")) == str(student_id)),
                    None
                )

                if student is not None:
                    st.session_state.is_logged_in = True
                    st.session_state.user_role = "student"
                    st.session_state.student_data = student

                    st.toast(f"Welcome back {student['name']}")
                    time.sleep(1)
                    st.rerun()

                else:
                    st.error("Face matched a classifier ID, but no student record exists.")
                    show_reg = True  
            if show_reg== True:
                 with st.container(border=True):
                      st.header("Register")
                      name=st.text_input("enter your name")
                      st.subheader("Optional: Voice Enrollment")
                      st.info("for voice only attendence")
                      audio_data=None
                      try:
                           audio_data=st.audio_input("record a short phrase like, I am present")
                      except Exception as e:
                           st.error(e)
                      if st.button('Create Account', type='primary'):
                        if name:
                            with st.spinner('Creating profile..'):
                                imgg = np.array(Image.open(img).convert("RGB"))
                                encodings= get_face_embedings(imgg)
                                if encodings:
                                    face_emb = encodings[0].tolist()

                                    voice_emb = None
                                    if audio_data:
                                        voice_emb = get_embeddings(audio_data.read())

                                    response_data = create_student(name, face_embedding=face_emb, voice_embedding=voice_emb)

                                    if response_data:
                                        train_classifier()
                                        st.session_state.is_logged_in = True
                                        st.session_state.user_role = 'student'
                                        st.session_state.student_data = response_data[0]
                                        st.toast(f'Profile Created! Hi {name}!')
                                        time.sleep(1)
                                        st.rerun()
                                else:
                                    st.error('Couldnt capture your facial features for registration')

                        else:
                            st.warning('Please enter your name!')

                                                                         
                                     
                                          
                                        
                 
              

    st.space()
    