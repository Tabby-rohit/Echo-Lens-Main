import streamlit as st
from src.database.config import supabase
import pandas as pd
from src.pipelines.voicepipeline import process_bulk_audio
from src.database.db import enroll_student
from src.components.attendence_result_dialog import show_attendence_result
from datetime import datetime
@st.dialog("record voice here")
def voice_attendence_dialog(selected_subject):
    st.write("record your voice for scan")
    vc=st.audio_input("speak loud and clear")
    if st.button("analyse",width="stretch"):
        with st.spinner("processing audio"):
            if not vc:
                st.error("no audio to analyse")
            else: 
                    enrolled_res=supabase.table("subject_students").select("*,students(*)").eq("subject_id",selected_subject).execute()
                    enrolled_students=enrolled_res.data
                    if not enrolled_students:
                        st.warning("No students enrolled in this course")
                    else:
                        candidate_dict={
                            s["students"]["student_id"]:s["students"]["voice_embedding"] for s in enrolled_students if s["students"].get("voice_embedding")
                        }
                        print(candidate_dict)
                        if not candidate_dict:
                            st.warning(" no students have give their voice ")
                        audio_bytes=vc.read()
                        print(audio_bytes)    
                        detected_scores=process_bulk_audio(audio_bytes,candidate_dict)
                        print(detected_scores)
                        results,attendence_logs=[],[]
                        for node in enrolled_students:
                            student=node["students"]
                            current_timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
                            score=detected_scores.get(student["student_id"],0.0)
                            print(score)
                            is_present=bool(score>0.0)
                            results.append({
                            "Name":student["name"],
                            "id":student["student_id"],
                            "score": score if is_present else "0.0",
                            "status":"present" if is_present else "absent" 
                            }
                            )
                            attendence_logs.append({
                            "timestamp":current_timestamp,
                            "subject_id":node["subject_id"],
                            "student_id":student["student_id"],
                            "is_present":is_present
                            })
                        st.session_state.voice_attendance_results =(pd.DataFrame(results), attendence_logs)  
                    if st.session_state.get('voice_attendance_results'):
                        st.divider()
                        df_results, logs = st.session_state.voice_attendance_results
                        show_attendence_result(df_results, logs)                               

