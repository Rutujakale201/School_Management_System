from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
import os

from models.student import Student
from models.attendance import Attendance

student_bp = Blueprint("student", __name__)

UPLOAD_FOLDER = "static/images/students"


# ===========================================
# View All Students
# ===========================================

@student_bp.route("/students")
def students():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student_list = Student.get_all_students()

    return render_template(
        "students.html",
        students=student_list
    )


# ===========================================
# Add Student
# ===========================================

@student_bp.route("/students/add", methods=["GET", "POST"])
def add_student():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        roll_no = request.form["roll_no"]
        admission_no = request.form["admission_no"]
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        gender = request.form["gender"]
        dob = request.form["dob"]
        student_class = request.form["class"]
        division = request.form["division"]
        father_name = request.form["father_name"]
        mother_name = request.form["mother_name"]
        parent_mobile = request.form["parent_mobile"]
        student_mobile = request.form["student_mobile"]
        email = request.form["email"]
        username = request.form["username"]
        password = request.form["password"]
        address = request.form["address"]
        admission_date = request.form["admission_date"]

        photo = request.files["photo"]

        filename = ""

        if photo and photo.filename != "":

            filename = secure_filename(photo.filename)

            os.makedirs(
                UPLOAD_FOLDER,
                exist_ok=True
            )

            photo.save(
                os.path.join(
                    UPLOAD_FOLDER,
                    filename
                )
            )

        Student.add_student(

    roll_no,
    admission_no,
    first_name,
    last_name,
    gender,
    dob,
    student_class,
    division,
    father_name,
    mother_name,
    parent_mobile,
    student_mobile,
    email,
    username,
    password,
    address,
    filename,
    admission_date

)

        flash(
            "Student Added Successfully.",
            "success"
        )

        return redirect(
            url_for("student.students")
        )

    return render_template(
        "add_student.html"
    )

# ===========================================
# Edit Student
# ===========================================

@student_bp.route("/students/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash("Student Not Found!", "danger")

        return redirect(url_for("student.students"))

    if request.method == "POST":

        roll_no = request.form["roll_no"]
        admission_no = request.form["admission_no"]
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        gender = request.form["gender"]
        dob = request.form["dob"]
        student_class = request.form["class"]
        division = request.form["division"]
        father_name = request.form["father_name"]
        mother_name = request.form["mother_name"]
        parent_mobile = request.form["parent_mobile"]
        student_mobile = request.form["student_mobile"]
        email = request.form["email"]
        address = request.form["address"]

        Student.update_student(

            id,
            roll_no,
            admission_no,
            first_name,
            last_name,
            gender,
            dob,
            student_class,
            division,
            father_name,
            mother_name,
            parent_mobile,
            student_mobile,
            email,
            address

        )

        flash(
            "Student Updated Successfully.",
            "success"
        )

        return redirect(
            url_for("student.students")
        )

    return render_template(
        "edit_student.html",
        student=student
    )


# ===========================================
# Delete Student
# ===========================================

@student_bp.route("/students/delete/<int:id>")
def delete_student(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash(
            "Student Not Found!",
            "danger"
        )

        return redirect(
            url_for("student.students")
        )

    Student.delete_student(id)

    flash(
        "Student Deleted Successfully.",
        "success"
    )

    return redirect(
        url_for("student.students")
    )


# ===========================================
# Search Student By Roll Number
# ===========================================

@student_bp.route("/students/search", methods=["GET", "POST"])
def search_student():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        roll_no = request.form["roll_no"]

        student = Student.search_roll(roll_no)

        if student:

            return redirect(
                url_for(
                    "student.student_profile",
                    id=student[0]
                )
            )

        flash(
            "Student Not Found.",
            "danger"
        )

    return render_template(
        "search_student.html"
    )

# ===========================================
# Student Profile
# ===========================================

@student_bp.route("/student/profile/<int:id>")
def student_profile(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash("Student Not Found!", "danger")

        return redirect(
            url_for("student.students")
        )

    percentage = Attendance.attendance_percentage(id)

    history = Attendance.student_history(id)

    return render_template(

        "student_profile.html",

        student=student,

        percentage=percentage,

        history=history

    )


# ===========================================
# Attendance History
# ===========================================

@student_bp.route("/students/history/<int:id>")
def attendance_history(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash("Student Not Found!", "danger")

        return redirect(
            url_for("student.students")
        )

    history = Attendance.student_history(id)

    percentage = Attendance.attendance_percentage(id)

    return render_template(

        "attendance_history.html",

        student=student,

        history=history,

        percentage=percentage

    )


# ===========================================
# Monthly Attendance Report
# ===========================================

@student_bp.route("/students/monthly/<int:id>")
def monthly_attendance(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash("Student Not Found!", "danger")

        return redirect(
            url_for("student.students")
        )

    report = Attendance.monthly_report(id)

    percentage = Attendance.attendance_percentage(id)

    return render_template(

        "monthly_attendance.html",

        student=student,

        report=report,

        percentage=percentage

    )


