import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import streamlit as st
from src.database.db import get_all_students

@st.cache_resource
def load_dlib_models():
    detector=dlib.get_frontal_face_detector()
    sp=dlib.shape_predictor(face_recognition_models.pose_predictor_model_location())
    facerec=dlib.face_recognition_model_v1(face_recognition_models.face_recognition_model_location())
    return detector,sp,facerec

def get_face_embedings(img_np):
    if img_np is None:
        return []

    if not isinstance(img_np, np.ndarray):
        img_np = np.array(img_np)

    # Ensure 3-channel RGB uint8 contiguous array for dlib
    if img_np.ndim == 2:
        img_np = np.stack([img_np] * 3, axis=-1)
    elif img_np.ndim == 3 and img_np.shape[2] == 4:
        img_np = img_np[:, :, :3]
    elif img_np.ndim == 3 and img_np.shape[2] == 1:
        img_np = np.concatenate([img_np] * 3, axis=-1)

    if img_np.dtype != np.uint8:
        img_np = np.clip(img_np, 0, 255).astype(np.uint8)

    img_np = np.ascontiguousarray(img_np)

    detector, sp, facerec = load_dlib_models()
    faces = detector(img_np, 1)
    if len(faces) == 0:
        faces = detector(img_np, 0)

    encodings = []
    for face in faces:
        shape = sp(img_np, face)
        face_discriptor = facerec.compute_face_descriptor(img_np, shape, 1)  # 128 embeddings
        encodings.append(np.array(face_discriptor, dtype=np.float64))
    return encodings



@st.cache_resource
def get_trained_model():
    students = get_all_students()

    if not students:
        print("No students found in database")
        return None

    x = []
    y = []

    for student in students:
        embedding = student.get("face_embedding")
        student_id = student.get("student_id")

        if embedding is None or student_id is None:
            continue

        try:
            if isinstance(embedding, str):
                import json
                try:
                    embedding = json.loads(embedding)
                except Exception:
                    pass

            embedding = np.asarray(
                embedding, dtype=np.float64
            ).reshape(-1)

            if embedding.shape[0] != 128:
                print("Invalid embedding:", student_id)
                continue

            x.append(embedding)
            y.append(student_id)

        except (TypeError, ValueError) as e:
            print("Embedding error:", e)

    if not x:
        print("No valid face embeddings found")
        return None

    x = np.asarray(x, dtype=np.float64)

    print("Training data shape:", x.shape)
    print("Student IDs:", set(y))

    return {"x": x, "y": y}


def train_classifier():
    get_trained_model.clear()
    return get_trained_model() is not None



def pridict_attendence(class_img):
    embeddings = get_face_embedings(class_img)
    detected_students = {}

    model = get_trained_model()

    if not model:
        print("ERROR: Trained model not found")
        return {}, [], len(embeddings)

    x = np.asarray(model["x"], dtype=np.float64)
    y = list(model["y"])

    print("Captured faces:", len(embeddings))
    print("Stored embeddings shape:", x.shape)
    print("Stored student IDs:", set(y))

    if len(x) == 0 or len(y) == 0 or len(x) != len(y):
        print("ERROR: Invalid training data")
        return {}, sorted(set(y)), len(embeddings)

    if x.ndim != 2:
        print("ERROR: Stored embeddings must be a 2D array")
        return {}, sorted(set(y)), len(embeddings)

    if x.shape[1] != 128:
        print("ERROR: Expected 128-dimensional embeddings")
        return {}, sorted(set(y)), len(embeddings)

    all_students = sorted(set(y))
    threshold = 0.6

    for embedding in embeddings:
        embedding = np.asarray(embedding, dtype=np.float64).reshape(-1)

        if embedding.shape[0] != x.shape[1]:
            print("ERROR: Captured and stored embedding sizes differ")
            continue

        distances = np.linalg.norm(x - embedding, axis=1)
        best_index = int(np.argmin(distances))
        best_score = float(distances[best_index])
        predicted_id = y[best_index]

        print("Closest student ID:", predicted_id)
        print("Best face distance:", best_score)

        if best_score <= threshold:
            detected_students[predicted_id] = True
        else:
            print("Face rejected: distance exceeds threshold")

    return detected_students, all_students, len(embeddings)


predict_attendance = pridict_attendence
