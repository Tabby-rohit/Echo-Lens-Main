from src.database.config import supabase
import bcrypt
def hashpass(p):
    return bcrypt.hashpw(p.encode(),bcrypt.gensalt()).decode()
def checkpass(pwd,hashpwd):
    return bcrypt.checkpw(pwd.encode(),hashpwd.encode())



def check_teacher_exist(username):
    #checks unique useranme
    response=supabase.table("teacher").select("username").eq("username",username).execute()
    return len(response.data)>0
def create_teacher(username,password,name):
    data={"name":name,"username":username,"password":hashpass(password)}
    res=supabase.table("teacher").insert(data).execute()
    return res.data

def teacher_login(username,password):
    res=supabase.table("teacher").select("*").eq("username",username).execute()
    if not res.data:
        return None
    teacher=res.data[0]
    if checkpass(password,teacher["password"]):
        return teacher
    return None

def get_all_students():
    response=supabase.table("students").select("*").execute()
    return response.data

def create_student(new_name, face_embedding=None, voice_embedding=None):
    data = {'name': new_name, 'face_embedding':face_embedding, "voice_embedding": voice_embedding}
    response = supabase.table('students').insert(data).execute()
    return response.data

def create_subject(sub_code,sub_name,sub_section,teacherid):
    data={"subject_code":sub_code,"name":sub_name,"section":sub_section,"teacher_id":teacherid}
    response = supabase.table('subjects').insert(data).execute()
    return response.data
def get_teacher_subjects(teacher_id):
    response=supabase.table("subjects").select("*,subject_students(count),attendance_logs(timestamp)").eq("teacher_id",teacher_id).execute()
    subject= response.data

    for sub in subject:
        sub['total_students']=sub.get("subject_students",[{}])[0].get('count',0)if sub.get("subject_students") else 0
        attendence=sub.get('attendance_logs',[])
        unique_session=len(set( log['timestamp'] for log in attendence ))
        sub['total_class']=unique_session
    return subject
def enroll_student(studentid,subjectid):
    data={"subject_id":subjectid,"student_id":studentid}
    res=supabase.table("subject_students").insert(data).execute()
    return res
def unenroll_student(studentid,subjectid):
    res=supabase.table("subject_students").delete().eq("student_id",studentid).eq("subject_id",subjectid).execute()
    return res

def get_enrolled_subjects(studentid):
    res= supabase.table("subject_students").select("*,subjects(*)").eq("student_id",studentid).execute()
    return res.data

def get_attendence_logs(studentid):
    res= supabase.table("attendance_logs").select("*,subjects(*)").eq("student_id",studentid).execute()
    return res.data
        
def create_attendence_logs(logs):
    res=supabase.table("attendance_logs").insert(logs).execute()
    return res

def get_attendance_for_teacher(teacher_id):
    response = supabase.table('attendance_logs').select("*, subjects!inner(*)").eq('subjects.teacher_id', teacher_id).execute()
    return response.data
