# 🔒 Lock System Using Facial Recognition  

A **Python-based facial recognition security system** that allows authorized users to unlock access, manage faces, and monitor unauthorized attempts using real-time camera detection.  

This project uses **OpenCV** and **face_recognition** to identify faces, log unauthorized access attempts, and secure access with **password authentication**.  

---

## 🧠 Overview  

This system provides two levels of security:  
1. **Face-based authentication** — unlock the system using registered faces.  
2. **Admin access** — secured by username and password.  

All captured faces are stored locally, and the system automatically logs any unauthorized access attempts.  

---

## ✨ Features  

✅ **Two-Step Security** — Face unlock or admin login.  
✅ **Add New Faces** — Capture and store new face data via webcam.  
✅ **Identify Person** — Recognize known faces in real-time.  
✅ **Unauthorized Face Logging** — Logs every unknown face attempt with timestamp.  
✅ **Password Protection** — Change and save passwords securely in `password.txt`.  
✅ **Search Faces** — Find and display a stored face by name.  
✅ **View System Logs** — Review unauthorized access attempts.  
✅ **Update or Remove Faces** — Modify or delete stored facial data.  
✅ **Show All Registered Faces** — List all faces saved in the system.  

---

## 🧱 Project Structure  

FaceRecognitionSystem/

│

├── faces/ # Directory storing all captured face images

├── access_logs.txt # Log file for unauthorized attempts

├── password.txt # Stores the encrypted or plain password

├── FaceRecognitionSystem.py # Main Python script (this file)

└── README.md # Documentation


---

## ⚙️ How It Works  

1. **Start the System**  
   - Choose between:
     - `1. Open Lock` → Use face recognition  
     - `2. Admin Access` → Login using username & password  

2. **Face Recognition**  
   - The camera captures your face and compares it with stored encodings.  
   - If matched → Access granted ✅  
   - If not matched → Unauthorized attempt is logged ⚠️  

3. **Admin Menu**  
   Once authenticated as admin, you can:  
   - Add or remove faces  
   - Identify a person  
   - Update face data  
   - Search or view saved faces  
   - Change password  
   - View system logs  

---

## 🖥️ Admin Menu Options  

1. Add a New Face

2. Remove a Face

3. Show All Faces

4. Identify a Person

5. Update Face Data

6. Search Face by Name

7. System Logs

8. Change Password

9. Exit


---

## 👨‍💻 Developer

**Abdullah Akram**  
📍 Pakistan  
💻 Android & Web Developer  
📧 [Email](mailto:m.abdullahakram01@gmail.com)  
🔗 [GitHub](#) 

---

## 📄 License

This project is for **personal or educational use only**.  
© 2024 The Amazing Minds. All Rights Reserved.

---

⭐ **If you like this app, please give it a star on GitHub!**

---

## 🚀 Getting Started  

### 🔧 Prerequisites  

Make sure you have **Python 3.8+** installed.  
Then install the required libraries:  

```bash
pip install opencv-python face_recognition numpy

