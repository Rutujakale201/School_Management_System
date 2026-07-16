from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from models.student import Student
from models.attendance import Attendance
from models.fees import Fees
from models.marks import Marks


student_auth_bp = Blueprint(
    "student_auth",
    __name__
)
# ==========================================
# Student Login
# ==========================================

@student_auth_bp.route("/student/login", methods=["GET", "POST"])
def student_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        student = Student.student_login(
            username,
            password
        )

        if student:

            session["student"] = student[0]

            flash(
                "Student Login Successful!",
                "success"
            )

            return redirect(
                url_for("student_auth.student_dashboard")
            )

        else:

            flash(
                "Invalid Username or Password!",
                "danger"
            )

    return render_template(
        "student_login.html"
    )
# ==========================================
# Student Dashboard
# ==========================================

@student_auth_bp.route("/student/dashboard")
def student_dashboard():

    if "student" not in session:

        return redirect(
            url_for("student_auth.student_login")
        )

    student = Student.get_student(
        session["student"]
    )

    return render_template(
        "student_dashboard.html",
        student=student
    )
# ==========================================
# Student Profile
# ==========================================

@student_auth_bp.route("/student/profile")
def student_profile():

    if "student" not in session:

        return redirect(
            url_for("student_auth.student_login")
        )

    student = Student.get_student(
        session["student"]
    )

    percentage = Attendance.attendance_percentage(
        session["student"]
    )

    history = Attendance.student_history(
        session["student"]
    )

    return render_template(

        "student_profile.html",

        student=student,

        percentage=percentage,

        history=history

    )
# ==========================================
# Student Attendance
# ==========================================

@student_auth_bp.route("/student/attendance")
def student_attendance():

    if "student" not in session:

        return redirect(
            url_for("student_auth.student_login")
        )

    student = Student.get_student(
        session["student"]
    )

    history = Attendance.student_history(
        session["student"]
    )

    percentage = Attendance.attendance_percentage(
        session["student"]
    )

    return render_template(

        "attendance_history.html",

        student=student,

        history=history,

        percentage=percentage

    )
# ==========================================
# Student Fees
# ==========================================

@student_auth_bp.route("/student/fees")
def student_fees():

    if "student" not in session:

        return redirect(
            url_for("student_auth.student_login")
        )

    student = Student.get_student(
        session["student"]
    )

    fees = Fees.get_student_fees(
        session["student"]
    )

    return render_template(

        "student_fees.html",

        student=student,

        fees=fees

    )
# ==========================================
# Student Result
# ==========================================

@student_auth_bp.route("/student/result")
def student_result():

    if "student" not in session:

        return redirect(
            url_for("student_auth.student_login")
        )

    student = Student.get_student(
        session["student"]
    )

    marks = Marks.get_student_marks(
        session["student"]
    )

    return render_template(

        "student_result.html",

        student=student,

        marks=marks

    )
# ==========================================
# Student Logout
# ==========================================

@student_auth_bp.route("/student/logout")
def student_logout():

    if "student" in session:

        session.pop("student")

    flash(
        "Student Logged Out Successfully.",
        "success"
    )

    return redirect(
        url_for("student_auth.student_login")
    )

