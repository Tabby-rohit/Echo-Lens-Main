import streamlit as st
from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
from src.components.subject_card import subject_card
from src.components.attendence_result_dialog import attendence_result_dialog
from src.components.voice_attendence_dialog import voice_attendence_dialog
from src.database.db import get_attendance_for_teacher
import numpy as np
from src.pipelines.facepipline import pridict_attendence
import pandas as pd
from PIL import Image
from src.database.config import supabase
from datetime import datetime
from src.components.add_photos_dialog import add_photos_dialog
from src.database.db import check_teacher_exist,create_teacher,teacher_login,get_teacher_subjects
def teacher_screen():
    style_base_layout()
    style_background_dashboard()
    if "teacher_data" in st.session_state:
        teacher_dashboard()
    
    elif "teacher_login_type" not in st.session_state or st.session_state.teacher_login_type=="login":
        teacher_screen_login()
    elif st.session_state.teacher_login_type=="register":
        teacher_screen_register()     
    
def teacher_dashboard():
    teacher_data=st.session_state.teacher_data
    
    c1,c2=st.columns(2)
    with c1:
            header_dashboard()
    with c2:
            if st.button("Logout",shortcut="control+backspace"):
                st.session_state['is_logged_in']=False
                del st.session_state.teacher_data 
                st.rerun()
    st.subheader(f"Welcome {teacher_data['name']}")
    st.space()
    if "current_teacher_tab" not in st.session_state:
         st.session_state.current_teacher_tab="take_attendence"
    tab1,tab2,tab3=st.columns(3)      
    with tab1:
        type1="primary" if st.session_state.current_teacher_tab=="take_attendence"else "tertiary"
        if st.button("Take Attendence",width="stretch",type=type1):
            st.session_state.current_teacher_tab="take_attendence"
            st.rerun()
    with tab2:
        type2="primary" if st.session_state.current_teacher_tab=="manage_subject"else "tertiary"
        if st.button("Manage Subjects",width="stretch",type=type2):
            st.session_state.current_teacher_tab="manage_subject"
            st.rerun()    
    with tab3:
        type3="primary" if st.session_state.current_teacher_tab=="attendence_record"else "tertiary"
        if st.button("Attendence Records",width="stretch",type=type3):
            st.session_state.current_teacher_tab="attendence_record"
            st.rerun()   
    if st.session_state.current_teacher_tab=="take_attendence":
        teacher_tab_take_attendence()        
    elif  st.session_state.current_teacher_tab=="manage_subject":
        teacher_tab_manage_subject()
    elif st.session_state.current_teacher_tab=="attendence_record":
        teacher_tab_attendence_record()
    else:
        st.error("invalid input")    

def  teacher_tab_take_attendence():
    teacher_id = st.session_state.teacher_data['teacher_id']
    st.header('Take AI Attendance')


    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    subjects = get_teacher_subjects(teacher_id)

    if not subjects:
        st.warning('You havent created any subjects yet! Please create one to begin!')
        return
    
    subject_options = {f"{s['name']} - {s['subject_code']}": s['subject_id'] for s in subjects}

    col1, col2 = st.columns([3,1], vertical_alignment='bottom')

    with col1:
        selected_subject_label = st.selectbox('Select Subject', options=list(subject_options.keys()))

    with col2:
        if st.button('Add Photos', type='primary', icon=':material/photo_prints:', width='stretch'):
            add_photos_dialog()
    st.divider()
    selected_subject=subject_options[selected_subject_label]

    if st.session_state.attendance_images :
        gallary_cols=st.columns(4)
        for idx,images in enumerate(st.session_state.attendance_images):
            with gallary_cols[idx % 4]:
                st.image(image= images,width="stretch",caption=f'photo{idx+1}')

    t1,t2,t3=st.columns(3)
    with t1:
        if st.button("clear images",width="stretch",type="tertiary"):
            st.session_state.attendance_images=[]
            st.rerun()
    with t2:
        has_photos=bool(st.session_state.attendance_images)
        if st.button("scan for attendence",width="stretch"):
            with st.spinner("Deep searching classroom images"):
                if  not has_photos:
                    st.error("please upload images")
                detected_faces={}
                for idx,img in enumerate(st.session_state.attendance_images):
                    img_np=np.array(img.convert("RGB"))
                    deteccted,_,_=pridict_attendence(img_np)
                    if deteccted:
                        for sid in deteccted:
                            student_id=int(sid)
                            detected_faces.setdefault(student_id,[]).append(f"photo {idx+1}" )

                            enrolled_res=supabase.table("subject_students").select("*,students(*)").eq("subject_id",selected_subject).execute()
                            enrolled_students=enrolled_res.data
                            if not enrolled_students:
                                st.warning("No students enrolled in this course")
                            else:
                                results,attendence_logs=[],[]
                                for node in enrolled_students:
                                    student=node["students"]
                                    current_timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
                                    sources=detected_faces.get(int(student["student_id"]),[])
                                    is_present=len(sources)>0
                                    results.append({
                                            "Name":student["name"],
                                            "id":student["student_id"],
                                            "source": ",".join(sources ) if is_present else "-",
                                            "status":"present" if is_present else "absent" 
                                            }
                                            )
                                    attendence_logs.append({
                                        "timestamp":current_timestamp,
                                        "subject_id":node["subject_id"],
                                        "student_id":student["student_id"],
                                        "is_present":is_present
                                    })

                                    attendence_result_dialog(pd.DataFrame(results),attendence_logs)
                                    



    with t3:
        if st.button("Use voice attendence ",width="stretch"):
            voice_attendence_dialog(selected_subject)        







def  teacher_tab_manage_subject():
    teacher_id= st.session_state.teacher_data["teacher_id"]
    col1,col2=st.columns(2)
    with col1:
        st.header("Manage subjects")
    with col2:
        if st.button("create New subject", width="stretch"):
            create_subject_dialog(teacher_id)
    subjects=get_teacher_subjects(teacher_id) 
    if subjects:
        for subject in subjects:
            stats=[("👥","student",subject["total_students"]),("🕒","Classes",subject["total_class"])]
            def share_btn():
                if st.button(f"share code for {subject['name']}", key=f"{subject['subject_code']}"):
                        share_subject_dialog(subject["name"],subject["subject_code"])       
            st.space()

            subject_card(
            name = subject['name'],
            code = subject['subject_code'],
            section = subject['section'],
            stats=stats,
            footer_callback=share_btn
                
        )
         # share_btn()
    else:
        st.info("NO SUBJECTS FOUND. CREATE ONE ABOVE")      
def create_subject():
    st.header("create subject")

def  teacher_tab_attendence_record():
    st.header("Attendee Records")
    teacher_id = st.session_state.teacher_data['teacher_id']

    records = get_attendance_for_teacher(teacher_id)

    if not records:
        st.error("no records")
        return
    
    data = []

    for r in records:
        ts = r.get('timestamp')

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N'A",
            "Subject": r['subjects']['name'],
            "Subject Code":r['subjects']['subject_code'],
            "is_present": bool(r.get('is_present', False))
        })


    df = pd.DataFrame(data)



    summary = (
        df.groupby(['ts_group', 'Time', 'Subject', 'Subject Code'])
        .agg(
            Present_Count = ('is_present', 'sum'),
            Total_Count =('is_present', 'count')
        ).reset_index()

    )

    summary['Attendance Stats'] = (
        "✅ " + summary['Present_Count'].astype(str) + " /"
        + summary['Total_Count'].astype(str) + ' Students'
    )

    display_df = ( summary.sort_values(by='ts_group' ,ascending=False)
                  [['Time', 'Subject', 'Subject Code', 'Attendance Stats']]
                  )
    
    st.dataframe(display_df, width='stretch', hide_index=True)                                

def login_teacher(username,password):
    if not username or not password:
        return False
    teacher=teacher_login(username,password)
    if teacher:
        st.session_state.user_role="teacher"
        st.session_state.teacher_data= teacher
        st.session_state.is_logged_in=True
        return True


def teacher_screen_login():
    c1,c2=st.columns(2)
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to home",shortcut="control+backspace"):
            st.session_state['login_type']=None 
            st.rerun()  

    st.header("Login Using Password",text_alignment="center") 
    st.space()

    teacher_username=st.text_input("Enter username")
    teacher_password=st.text_input("Enter password",type="password")
    st.divider()
    btnc1,btnc2=st.columns(2)
    with btnc1:
        if st.button("Login",icon=":material/passkey:",shortcut="control+enter",width="stretch"):
            if login_teacher(teacher_username,teacher_password):
                st.toast("welcome back")
                import time
                time.sleep(2)
                st.rerun()
            else:
                st.error("invalid username or password")    
    with btnc2:
        if st.button("Register Instead",icon=":material/passkey:",type="primary",width="stretch"):
            st.session_state.teacher_login_type="register" 
            st.rerun()

def register_teacher(teacher_username,teacher_name,teacher_password,teacher_password_confirm):
    if not teacher_username or not teacher_name or not teacher_password or not teacher_password_confirm:
        return False,"ALL Fields are required !"
    if check_teacher_exist(teacher_username):
        return False,"User already exists"
    if teacher_password_confirm!=teacher_password:
        return False,"Confirm password must match password"
    try:
        create_teacher(teacher_username,teacher_password,teacher_name)
        return True,"Succesfull Registration now you can login"
    except Exception as e:
        return False,e

def teacher_screen_register(): 
    c1,c2=st.columns(2)
    with c1:
            header_dashboard()
    with c2:
            if st.button("Go back to home",shortcut="control+backspace"):
                st.session_state['login_type']=None   
    
    st.header("Register Your Teacher Profile")
    st.space()

    teacher_username=st.text_input("Enter Username")
    teacher_name=st.text_input("Enter Name")
    teacher_password=st.text_input("Enter Password",type="password")
    teacher_password_confirm=st.text_input("Confirm Password",type="password")
    st.divider()
    btnc1,btnc2=st.columns(2)
    with btnc1:
        if st.button("Register Now",icon=":material/passkey:",type="secondary",width="stretch",shortcut="control+enter"):
            success,message=register_teacher(teacher_username,teacher_name,teacher_password,teacher_password_confirm) 
            if success:
                st.success(message)
                import time
                time.sleep(2)
                st.session_state.teacher_login_type="login"
                st.rerun()
            else:
                st.error(message)    
    with btnc2:
        if st.button("Login Instead",type="primary",icon=":material/passkey:",width="stretch"):
            st.session_state.teacher_login_type="login" 
            st.rerun() 
           

