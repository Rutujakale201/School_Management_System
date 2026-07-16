from flask import Flask, render_template, session, redirect, url_for
from config import Config
from database.db import mysql

# Import Models
from models.student import Student
from models.teacher import Teacher
from models.attendance import Attendance
from models.marks import Marks
from routes.student_auth import student_auth_bp

# Import Blueprints
from routes.auth import auth_bp
from routes.student import student_bp
from routes.teacher import teacher_bp
from routes.attendance import attendance_bp
from routes.fees import fees_bp
from routes.marks import marks_bp
from routes.face import face_bp

# Create Flask App
app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)

# Secret Key
app.secret_key = "school_management_secret_key"

# Initialize MySQL
mysql.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(teacher_bp)
app.register_blueprint(attendance_bp)
app.register_blueprint(fees_bp)
app.register_blueprint(marks_bp)
app.register_blueprint(student_auth_bp)
app.register_blueprint(face_bp)


# ==============================
# Home Page
# ==============================

@app.route("/")
def home():
    return render_template("home.html")


# ==============================
# Dashboard
# ==============================

@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    total_students = len(Student.get_all_students())
    total_teachers = len(Teacher.get_all_teachers())
    total_attendance = len(Attendance.get_all_attendance())
    total_marks = len(Marks.get_all_marks())

    total_users = 1

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_teachers=total_teachers,
        total_attendance=total_attendance,
        total_marks=total_marks,
        total_users=total_users
    )


# ==============================
# Profile
# ==============================

@app.route("/profile")
def profile():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    return render_template("profile.html")


# ==============================
# Run Application
# ==============================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )