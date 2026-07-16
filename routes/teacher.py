from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.teacher import Teacher

teacher_bp = Blueprint("teacher", __name__)


# ==========================================
# View Teachers
# ==========================================
@teacher_bp.route("/teachers")
def teachers():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    teachers = Teacher.get_all_teachers()

    return render_template(
        "teachers.html",
        teachers=teachers
    )


# ==========================================
# Add Teacher
# ==========================================
@teacher_bp.route("/teachers/add", methods=["GET", "POST"])
def add_teacher():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        teacher_id = request.form["teacher_id"]
        name = request.form["name"]
        gender = request.form["gender"]
        qualification = request.form["qualification"]
        subject = request.form["subject"]
        experience = request.form["experience"]
        mobile = request.form["mobile"]
        email = request.form["email"]
        address = request.form["address"]
        joining_date = request.form["joining_date"]
        salary = request.form["salary"]

        photo = ""

        Teacher.add_teacher(
            teacher_id,
            name,
            gender,
            qualification,
            subject,
            experience,
            mobile,
            email,
            address,
            photo,
            joining_date,
            salary
        )

        flash("Teacher Added Successfully!", "success")

        return redirect(url_for("teacher.teachers"))

    return render_template("add_teacher.html")


# ==========================================
# Edit Teacher
# ==========================================
@teacher_bp.route("/teachers/edit/<int:id>", methods=["GET", "POST"])
def edit_teacher(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    teacher = Teacher.get_teacher_by_id(id)

    if request.method == "POST":

        teacher_id = request.form["teacher_id"]
        name = request.form["name"]
        gender = request.form["gender"]
        qualification = request.form["qualification"]
        subject = request.form["subject"]
        experience = request.form["experience"]
        mobile = request.form["mobile"]
        email = request.form["email"]
        address = request.form["address"]
        joining_date = request.form["joining_date"]
        salary = request.form["salary"]

        photo = teacher[10]

        Teacher.update_teacher(
            id,
            teacher_id,
            name,
            gender,
            qualification,
            subject,
            experience,
            mobile,
            email,
            address,
            photo,
            joining_date,
            salary
        )

        flash("Teacher Updated Successfully!", "success")

        return redirect(url_for("teacher.teachers"))

    return render_template(
        "edit_teacher.html",
        teacher=teacher
    )


# ==========================================
# Delete Teacher
# ==========================================
@teacher_bp.route("/teachers/delete/<int:id>")
def delete_teacher(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    Teacher.delete_teacher(id)

    flash("Teacher Deleted Successfully!", "danger")

    return redirect(url_for("teacher.teachers"))


# ==========================================
# Search Teacher
# ==========================================
@teacher_bp.route("/teachers/search", methods=["POST"])
def search_teacher():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    keyword = request.form["keyword"]

    teachers = Teacher.search_teacher(keyword)

    return render_template(
        "teachers.html",
        teachers=teachers
    )


# ==========================================
# Teacher Profile
# ==========================================
@teacher_bp.route("/teacher/profile/<int:id>")
def teacher_profile(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    teacher = Teacher.get_teacher_by_id(id)

    return render_template(
        "profile.html",
        teacher=teacher
    )