import getpass
import cv2
import face_recognition
import os
from datetime import datetime


# Predefined username 
USERNAME = "admin"

# Directory to store face images
FACE_DATA_DIR = "faces"
os.makedirs(FACE_DATA_DIR, exist_ok=True)

# Log file path
LOG_FILE = "access_logs.txt"

# Predefined username and password
PASSWORD_FILE = "password.txt"



def log_attempt(name):
    with open(LOG_FILE, "a") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"{timestamp} - Unauthorized access attempt by: {name}\n")

def view_logs():
    if not os.path.exists(LOG_FILE):
        print("No log entries found.")
        return
    
    with open(LOG_FILE, "r") as log:
        print("\nSystem Logs:")
        print(log.read())

def authenticate():
    attempts = 0
    max_attempts = 5
    print("Welcome to Face Recognition System")
    print("1. Open Lock")
    print("2. Admin Access")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        if recognize_face():
            print("Lock Opening...")
        else:
            print("Wrong Match! Access Denied.")
    elif choice == "2":
        while attempts < max_attempts:
            username = input("Enter Username: ")
            password = getpass.getpass("Enter Password: ")
            
            if username == USERNAME and password == PASSWORD:
                print("Access Granted!\n")
                return True
            elif username != USERNAME and password != PASSWORD:
                attempts += 1
                print(f"Invalid Username and Password! Attempts remaining: {max_attempts - attempts}\n")
            elif username != USERNAME:
                attempts += 1
                print(f"Invalid Username! Attempts remaining: {max_attempts - attempts}\n")
            else:
                attempts += 1
                print(f"Invalid Password! Attempts remaining: {max_attempts - attempts}\n")

        print("Too many failed attempts! Program terminated.")
        return False

#log_attempt(name) uses here
def recognize_face():
    known_faces = {}
    for file in os.listdir(FACE_DATA_DIR):
        face_path = os.path.join(FACE_DATA_DIR, file)
        image = cv2.imread(face_path)
        if image is None:
            continue
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        encodings = face_recognition.face_encodings(rgb_image)
        if encodings:
            known_faces[file] = encodings[0]
    
    cap = cv2.VideoCapture(0)
    print("Capturing face for recognition... Press 'q' to quit.")
    
    unauthorized_logged = False  # Flag to track if unauthorized attempt is logged
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame")
            continue
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        unknown_encodings = face_recognition.face_encodings(frame_rgb)
        
        recognized = False
        for unknown_encoding in unknown_encodings:
            for name, known_encoding in known_faces.items():
                matches = face_recognition.compare_faces([known_encoding], unknown_encoding)
                if True in matches:
                    cap.release()
                    cv2.destroyAllWindows()
                    return True  # Face matched
        
        if not recognized and not unauthorized_logged:
            log_attempt("Unknown")  # Log unauthorized attempt only once
            unauthorized_logged = True  # Set flag to prevent multiple logs
        
        cv2.imshow("Face Recognition", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    return False  # No match found

#log_attempt(name) uses here
def identify_person():
    known_faces = {}
    for file in os.listdir(FACE_DATA_DIR):
        face_path = os.path.join(FACE_DATA_DIR, file)
        image = cv2.imread(face_path)
        if image is None:
            continue
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        encodings = face_recognition.face_encodings(rgb_image)
        if encodings:
            known_faces[file] = encodings[0]
    
    cap = cv2.VideoCapture(0)
    print("Identifying person... Press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame")
            continue
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        unknown_encodings = face_recognition.face_encodings(frame_rgb)
        
        for unknown_encoding in unknown_encodings:
            for name, known_encoding in known_faces.items():
                matches = face_recognition.compare_faces([known_encoding], unknown_encoding)
                if True in matches:
                    cap.release()
                    cv2.destroyAllWindows()
                    print(f"Person Identified: {os.path.splitext(name)[0]}")
                    return
        
        print("Person not recognized.")
        log_attempt("Unknown")
        break
    
    cap.release()
    cv2.destroyAllWindows()

# Load password from file or set default
def load_password():
    if os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "r") as file:
            return file.read().strip()
    return "1234"  # Default password if file doesn't exist

# Save new password to file
def save_password(new_password):
    with open(PASSWORD_FILE, "w") as file:
        file.write(new_password)

# Load saved password
PASSWORD = load_password()

#change password
def change_password():
    global PASSWORD
    current_password = getpass.getpass("Enter current password: ")

    if current_password != PASSWORD:
        print("Incorrect password! Password change failed.")
        return

    new_password = getpass.getpass("Enter new password: ")
    confirm_password = getpass.getpass("Confirm new password: ")

    if new_password == confirm_password:
        PASSWORD = new_password  # Update in memory
        save_password(new_password)  # Save to file
        print("Password changed successfully!")
    else:
        print("Passwords do not match! Try again.")

def add_new_face():
    name = input("Enter the person's name: ").strip()
    if not name:
        print("Invalid name. Operation cancelled.")
        return

    face_path = os.path.join(FACE_DATA_DIR, f"{name}.jpg")

    # Check if a face with this name already exists
    if os.path.exists(face_path):
        print(f"Face with name '{name}' already exists. Choose another name.")
        return

    # Load existing face encodings
    known_faces = {}
    for file in os.listdir(FACE_DATA_DIR):
        existing_face_path = os.path.join(FACE_DATA_DIR, file)
        image = cv2.imread(existing_face_path)
        if image is None:
            continue
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        encodings = face_recognition.face_encodings(rgb_image)
        if encodings:
            known_faces[file] = encodings[0]

    cap = cv2.VideoCapture(0)
    print("Capturing face... Press 's' to save, 'q' to cancel.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame")
            continue

        cv2.imshow("Capture Face", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            face_encodings = face_recognition.face_encodings(frame_rgb)

            if not face_encodings:
                print("No face detected. Try again.")
                continue

            new_face_encoding = face_encodings[0]

            # Check for duplicate face
            for existing_name, known_encoding in known_faces.items():
                matches = face_recognition.compare_faces([known_encoding], new_face_encoding)
                if True in matches:
                    print(f"Duplicate face detected! '{existing_name}' already exists.")
                    cap.release()
                    cv2.destroyAllWindows()
                    return

            # Save the new face
            cv2.imwrite(face_path, frame)
            print(f"Face saved as {face_path}")
            break

        elif key == ord('q'):
            print("Operation cancelled.")
            break

    cap.release()
    cv2.destroyAllWindows()

def remove_face():
    name = input("Enter the name of the person to remove: ").strip()
    face_path = os.path.join(FACE_DATA_DIR, f"{name}.jpg")
    
    if os.path.exists(face_path):
        os.remove(face_path)
        print(f"Face data for '{name}' has been removed.")
    else:
        print(f"No face data found for '{name}'.")

def show_all_faces():
    faces = os.listdir(FACE_DATA_DIR)
    if not faces:
        print("No faces stored in the system.")
        return
    
    print("\nStored Faces:")
    for face in faces:
        print(f"- {os.path.splitext(face)[0]}")

def search_face_by_name():
    name = input("Enter the name to search: ").strip()
    face_path = os.path.join(FACE_DATA_DIR, f"{name}.jpg")
    if os.path.exists(face_path):
        image = cv2.imread(face_path)
        cv2.imshow(f"Face of {name}", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print(f"No face data found for '{name}'.")

def update_face_data():
    name = input("Enter the name whose face data you want to update: ").strip()
    face_path = os.path.join(FACE_DATA_DIR, f"{name}.jpg")
    
    if os.path.exists(face_path):
        cap = cv2.VideoCapture(0)
        print("Updating face data... Press 's' to save, 'q' to cancel.")
        
        while True:
            ret, frame = cap.read()
            cv2.imshow("Update Face Data", frame)
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('s'):
                cv2.imwrite(face_path, frame)
                print(f"Face data for '{name}' has been updated.")
                break
            elif key == ord('q'):
                print("Operation cancelled.")
                break
        
        cap.release()
        cv2.destroyAllWindows()
    else:
        print(f"No existing face data found for '{name}'.")

def show_menu():
    print("\nFace Recognition System Menu")
    print("1. Add a New Face")
    print("2. Remove a Face")
    print("3. Show All Faces")
    print("4. Identify a Person")
    print("5. Update Face Data")
    print("6. Search Face by Name")
    print("7. System Logs")
    print("8. Change Password")
    print("0. Exit")

def main():
    if not authenticate():
        return
    
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_new_face()
        elif choice == "2":
            remove_face()
        elif choice == "3":
            show_all_faces()
        elif choice == "4":
            identify_person()
        elif choice == "5":
            update_face_data()
        elif choice == "6":
            search_face_by_name()
        elif choice == "7":
            view_logs()
        elif choice == "8":
            change_password()
        elif choice == "0":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()