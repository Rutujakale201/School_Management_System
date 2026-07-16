# 🎓 School Management System

A complete School Management System developed using **Python Flask** and **MySQL**. The project helps schools manage students, teachers, attendance, marks, fees, and face recognition-based attendance.

---

# 🚀 Features

## 👨‍🎓 Student Management
- Add Student
- Update Student
- Delete Student
- View Student Details
- Student Login

## 👨‍🏫 Teacher Management
- Add Teacher
- Update Teacher
- Delete Teacher
- View Teacher Details

## 📅 Attendance Management
- Manual Attendance
- Today's Attendance
- Search Attendance by Roll Number
- Face Recognition Attendance
- Attendance Remarks
- Attendance Status (Present / Absent)

## 😊 Face Recognition Attendance
- Generate Face Encodings
- Live Camera Detection
- Automatic Attendance Marking
- Prevent Duplicate Attendance
- Unknown Face Detection

## 📚 Marks Management
- Add Marks
- Edit Marks
- Delete Marks
- Search Marks
- Student Result

## 💰 Fees Management
- Add Fees
- Update Fees
- Delete Fees
- View Fees Records

## 📊 Dashboard
- Total Students
- Total Teachers
- Total Attendance
- Total Marks
- Total Users

---

# 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- MySQL
- OpenCV
- face_recognition Library
- Pickle

---

# 📂 Project Structure

```
School Management System
│
├── app.py
├── config.py
├── requirements.txt
│
├── database
│   └── db.py
│
├── models
│   ├── student.py
│   ├── teacher.py
│   ├── attendance.py
│   ├── marks.py
│   └── face_recognition.py
│
├── routes
│   ├── auth.py
│   ├── student.py
│   ├── teacher.py
│   ├── attendance.py
│   ├── marks.py
│   ├── fees.py
│   └── face.py
│
├── templates
│
├── static
│   ├── css
│   ├── js
│   ├── images
│   └── face_data
│
└── encodings
    └── encodings.pkl
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/school-management-system.git
```

## Move to Project Folder

```bash
cd school-management-system
```

## Install Required Packages

```bash
pip install -r requirements.txt
```

## Configure Database

Create a MySQL database and import the SQL file.

Update your database credentials in:

```
config.py
```

Example:

```python
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_DB = "school_management"
```

---

# ▶️ Run Project

```bash
python app.py
```

Open Browser

```
http://127.0.0.1:5000
```

---

# 📸 Face Recognition Setup

1. Create folder

```
static/face_data
```

2. Add student face images.

Example

```
Rahul.jpeg
Rohan.jpeg
Priya.jpeg
```

3. Generate Face Encodings

```
Generate Face Encoding
```

4. Start Face Attendance

```
Face Attendance
```

---

# 📦 Required Libraries

```bash
Flask
Flask-MySQLdb
opencv-python
face_recognition
numpy
pickle
```

---

# 👩‍💻 Developed By

**Rutuja Kale**

Master of Computer Applications (MCA)

Python Flask Developer

---

# 📜 License

This project is developed for educational and learning purposes.