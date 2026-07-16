from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from datetime import date

from models.attendance import Attendance
from models.student import Student

attendance_bp = Blueprint("attendance", __name__)


# ==========================================
# View All Attendance
# ==========================================

@attendance_bp.route("/attendance")
def attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    attendance_list = Attendance.get_all_attendance()

    return render_template(
        "attendance.html",
        attendance=attendance_list
    )


# ==========================================
# Today's Attendance
# ==========================================

@attendance_bp.route("/attendance/today")
def today_attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    today = date.today()

    attendance = Attendance.today_attendance(today)

    return render_template(
        "attendance.html",
        attendance=attendance
    )
# ==========================================
# Add Attendance
# ==========================================

@attendance_bp.route("/attendance/add", methods=["GET", "POST"])
def add_attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    students = Student.get_all_students()

    if request.method == "POST":

        student_id = request.form["student_id"]
        attendance_date = request.form["attendance_date"]
        status = request.form["status"]
        remarks = request.form.get("remarks", "")

        check = Attendance.check_attendance(
            student_id,
            attendance_date
        )

        if check:

            flash(
                "Attendance already marked for this date.",
                "warning"
            )

            return redirect(
                url_for("attendance.add_attendance")
            )

        Attendance.add_attendance(
            student_id,
            attendance_date,
            status,
            remarks
        )

        flash(
            "Attendance Added Successfully.",
            "success"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    return render_template(
        "add_attendance.html",
        students=students
    )


# ==========================================
# Daily Attendance
# ==========================================

@attendance_bp.route("/attendance/daily", methods=["GET", "POST"])
def daily_attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    students = Student.get_all_students()

    if request.method == "POST":

        attendance_date = request.form["attendance_date"]

        for student in students:

            student_id = student[0]

            status = request.form.get(
                f"status_{student_id}",
                "Absent"
            )

            remarks = request.form.get(
                f"remarks_{student_id}",
                ""
            )

            check = Attendance.check_attendance(
                student_id,
                attendance_date
            )

            if not check:

                Attendance.add_attendance(
                    student_id,
                    attendance_date,
                    status,
                    remarks
                )

        flash(
            "Daily Attendance Saved Successfully.",
            "success"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    return render_template(
        "daily_attendance.html",
        students=students
    )
# ==========================================
# Edit Attendance
# ==========================================

@attendance_bp.route("/attendance/edit/<int:id>", methods=["GET", "POST"])
def edit_attendance(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    attendance = Attendance.get_attendance(id)

    students = Student.get_all_students()

    if not attendance:

        flash(
            "Attendance Record Not Found.",
            "danger"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    if request.method == "POST":

        student_id = request.form["student_id"]
        attendance_date = request.form["attendance_date"]
        status = request.form["status"]
        remarks = request.form.get("remarks", "")

        Attendance.update_attendance(
            id,
            student_id,
            attendance_date,
            status,
            remarks
        )

        flash(
            "Attendance Updated Successfully.",
            "success"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    return render_template(
        "edit_attendance.html",
        attendance=attendance,
        students=students
    )


# ==========================================
# Delete Attendance
# ==========================================

@attendance_bp.route("/attendance/delete/<int:id>")
def delete_attendance(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    attendance = Attendance.get_attendance(id)

    if not attendance:

        flash(
            "Attendance Record Not Found.",
            "danger"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    Attendance.delete_attendance(id)

    flash(
        "Attendance Deleted Successfully.",
        "success"
    )

    return redirect(
        url_for("attendance.attendance")
    )

# ==========================================
# Roll Number Wise Attendance
# ==========================================

@attendance_bp.route("/attendance/roll-search", methods=["GET", "POST"])
def roll_search():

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
                url_for("attendance.roll_search")
            )

        history = Attendance.student_history(student[0])

        percentage = Attendance.attendance_percentage(student[0])

        return render_template(
            "attendance_history.html",
            student=student,
            history=history,
            percentage=percentage
        )

    return render_template(
        "search_student.html"
    )


# ==========================================
# Bulk Attendance
# ==========================================

@attendance_bp.route("/attendance/bulk", methods=["GET", "POST"])
def bulk_attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    students = Student.get_all_students()

    if request.method == "POST":

        attendance_date = request.form["attendance_date"]

        for student in students:

            student_id = student[0]

            status = request.form.get(
                f"status_{student_id}",
                "Absent"
            )

            remarks = request.form.get(
                f"remarks_{student_id}",
                ""
            )

            if not Attendance.check_attendance(
                student_id,
                attendance_date
            ):

                Attendance.add_attendance(
                    student_id,
                    attendance_date,
                    status,
                    remarks
                )

        flash(
            "Bulk Attendance Saved Successfully.",
            "success"
        )

        return redirect(
            url_for("attendance.attendance")
        )

    return render_template(
        "bulk_attendance.html",
        students=students
    )
# ==========================================
# Monthly Attendance Report
# ==========================================

@attendance_bp.route("/attendance/monthly", methods=["GET", "POST"])
def monthly_attendance():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    report = None
    percentage = 0
    student = None

    if request.method == "POST":

        roll_no = request.form["roll_no"]
        month = request.form["month"]
        year = request.form["year"]

        student = Student.search_roll(roll_no)

        if not student:

            flash(
                "Student Not Found.",
                "danger"
            )

            return redirect(
                url_for("attendance.monthly_attendance")
            )

        report = Attendance.monthly_report(
            student[0],
            month,
            year
        )

        percentage = Attendance.attendance_percentage(
            student[0]
        )

    return render_template(
        "monthly_attendance.html",
        student=student,
        report=report,
        percentage=percentage
    )