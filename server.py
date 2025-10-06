import os
from fastapi import FastAPI, Request, UploadFile, File, Form, HTTPException
import uvicorn
import cv2
import face_recognition
import os
import numpy as np

app = FastAPI()

# Predefined username 
USERNAME = "admin"

# Directory to store face images
FACE_DATA_DIR = "faces"
os.makedirs(FACE_DATA_DIR, exist_ok=True)

# Log file path
LOG_FILE = "access_logs.txt"

# Predefined username and password
PASSWORD_FILE = "password.txt"

def load_password():
    if os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "r") as file:
            return file.read().strip()
    return "1234"  # Default password if file doesn't exist

PASSWORD = load_password()

def save_password(new_password:any):
    with open(PASSWORD_FILE, "w") as file:
        file.write(new_password)


@app.post("/change-pass")
async def change_password(request: Request):
    global PASSWORD
    data = await request.json()

    current_password = data["current_password"]
    print(current_password)
    print(PASSWORD)
    if current_password != PASSWORD:
        return {"status": 400, "message":"Incorrect password! Password change failed."}

    new_password = data["new_password"]
    confirm_password = data["confirm_password"]

    if new_password == confirm_password:
        PASSWORD = new_password  # Update in memory
        save_password(new_password)  # Save to file
        return {"status": 200, "message":"Password changed successfully!"}
    else:
        return {"status": 400, "message":"Passwords do not match! Try again."}

@app.get("/show-menu")
def show_menu():
    menu_options = {
        "1": "Add a New Face",
        "2": "Remove a Face",
        "3": "Show All Faces",
        "4": "Identify a Person",
        "5": "Update Face Data",
        "6": "Search Face by Name",
        "7": "System Logs",
        "8": "Change Password",
        "0": "Exit"
    }
    return {"menu": menu_options}

@app.post("/add_new_face/")
async def add_new_face(name: str = Form(...), image: UploadFile = File(...)):
    name = name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="Invalid name provided")

    face_path = os.path.join(FACE_DATA_DIR, f"{name}.jpg")

    # Check if the name already exists
    if os.path.exists(face_path):
        raise HTTPException(status_code=400, detail=f"Face with name '{name}' already exists")

    # Read uploaded image
    image_data = await image.read()
    nparr = np.frombuffer(image_data, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if frame is None:
        raise HTTPException(status_code=400, detail="Invalid image file")

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_encodings = face_recognition.face_encodings(frame_rgb)

    if not face_encodings:
        raise HTTPException(status_code=400, detail="No face detected. Try again.")

    new_face_encoding = face_encodings[0]

    # Load existing face encodings
    known_faces = {}
    for file in os.listdir(FACE_DATA_DIR):
        existing_face_path = os.path.join(FACE_DATA_DIR, file)
        existing_image = cv2.imread(existing_face_path)
        if existing_image is None:
            continue
        rgb_existing = cv2.cvtColor(existing_image, cv2.COLOR_BGR2RGB)
        existing_encodings = face_recognition.face_encodings(rgb_existing)
        if existing_encodings:
            known_faces[file] = existing_encodings[0]

    # Check for duplicate face
    for existing_name, known_encoding in known_faces.items():
        matches = face_recognition.compare_faces([known_encoding], new_face_encoding)
        if True in matches:
            raise HTTPException(status_code=400, detail=f"Duplicate face detected! '{existing_name}' already exists")

    # Save the new face image
    with open(face_path, "wb") as f:
        f.write(image_data)

    return {"message": f"Face for '{name}' added successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
