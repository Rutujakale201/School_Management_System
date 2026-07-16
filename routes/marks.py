from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from models.marks import Marks
from models.student import Student

marks_bp = Blueprint("marks", __name__)


# ==========================================
# View All Marks
# ==========================================

@marks_bp.route("/marks")
def marks():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    marks_list = Marks.get_all_marks()

    return render_template(
        "marks.html",
        marks=marks_list
    )


# ==========================================
# Add Marks
# ==========================================

@marks_bp.route("/marks/add", methods=["GET", "POST"])
def add_marks():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    students = Student.get_all_students()

    if request.method == "POST":

        student_id = request.form["student_id"]
        subject = request.form["subject"]
        exam_type = request.form["exam_type"]
        max_marks = request.form["max_marks"]
        obtained_marks = request.form["obtained_marks"]
        remarks = request.form.get("remarks", "")
        exam_date = request.form["exam_date"]

        percentage = (float(obtained_marks) / float(max_marks)) * 100

        grade = Marks.calculate_grade(percentage)

        Marks.add_marks(
            student_id,
            subject,
            exam_type,
            max_marks,
            obtained_marks,
            grade,
            remarks,
            exam_date
        )

        flash(
            "Marks Added Successfully.",
            "success"
        )

        return redirect(
            url_for("marks.marks")
        )

    return render_template(
        "add_marks.html",
        students=students
    )
# ==========================================
# Edit Marks
# ==========================================

@marks_bp.route("/marks/edit/<int:id>", methods=["GET", "POST"])
def edit_marks(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    mark = Marks.get_marks(id)
    students = Student.get_all_students()

    if not mark:

        flash(
            "Marks Record Not Found.",
            "danger"
        )

        return redirect(
            url_for("marks.marks")
        )

    if request.method == "POST":

        student_id = request.form["student_id"]
        subject = request.form["subject"]
        exam_type = request.form["exam_type"]
        max_marks = request.form["max_marks"]
        obtained_marks = request.form["obtained_marks"]
        remarks = request.form.get("remarks", "")
        exam_date = request.form["exam_date"]

        percentage = (float(obtained_marks) / float(max_marks)) * 100

        grade = Marks.calculate_grade(percentage)

        Marks.update_marks(
            id,
            student_id,
            subject,
            exam_type,
            max_marks,
            obtained_marks,
            grade,
            remarks,
            exam_date
        )

        flash(
            "Marks Updated Successfully.",
            "success"
        )

        return redirect(
            url_for("marks.marks")
        )

    return render_template(
        "edit_marks.html",
        mark=mark,
        students=students
    )


# ==========================================
# Delete Marks
# ==========================================

@marks_bp.route("/marks/delete/<int:id>")
def delete_marks(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    Marks.delete_marks(id)

    flash(
        "Marks Deleted Successfully.",
        "success"
    )

    return redirect(
        url_for("marks.marks")
    )

# ==========================================
# Student Result
# ==========================================

@marks_bp.route("/marks/result/<int:id>")
def student_result(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    if not student:

        flash(
            "Student Not Found.",
            "danger"
        )

        return redirect(
            url_for("marks.marks")
        )

    result = Marks.student_result(id)

    percentage = Marks.percentage(id)

    grade = Marks.calculate_grade(percentage)

    total = Marks.total_marks(id)

    maximum = Marks.maximum_marks(id)

    return render_template(
        "student_result.html",
        student=student,
        result=result,
        percentage=percentage,
        grade=grade,
        total=total,
        maximum=maximum
    )


# ==========================================
# Search Student Result
# ==========================================

@marks_bp.route("/marks/search", methods=["GET", "POST"])
def search_result():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        roll_no = request.form["roll_no"]

        student = Student.search_roll(roll_no)

        if not student:

            flash(
                "Student Not Found.",
                "danger"
            )

            return redirect(
                url_for("marks.search_result")
            )

        return redirect(
            url_for(
                "marks.student_result",
                id=student[0]
            )
        )

    return render_template(
        "search_result.html"
    )

