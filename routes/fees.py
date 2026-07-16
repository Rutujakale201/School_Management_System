from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from models.fees import Fees
from models.student import Student

fees_bp = Blueprint("fees", __name__)


# ==========================================
# View Fees
# ==========================================
@fees_bp.route("/fees")
def fees():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    fee_list = Fees.get_all_fees()

    return render_template(
        "fees.html",
        fees=fee_list
    )


# ==========================================
# Add Fees
# ==========================================
@fees_bp.route("/fees/add", methods=["GET", "POST"])
def add_fees():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    students = Student.get_all_students()

    if request.method == "POST":

        student_id = request.form["student_id"]

        total_fees = float(request.form["total_fees"])
        paid_amount = float(request.form["paid_amount"])

        balance = total_fees - paid_amount

        payment_date = request.form["payment_date"]
        payment_mode = request.form["payment_mode"]
        remarks = request.form["remarks"]

        Fees.add_fees(
            student_id,
            total_fees,
            paid_amount,
            balance,
            payment_date,
            payment_mode,
            remarks
        )

        flash("Fees Added Successfully", "success")

        return redirect(url_for("fees.fees"))

    return render_template(
        "add_fees.html",
        students=students
    )


# ==========================================
# Edit Fees
# ==========================================
@fees_bp.route("/fees/edit/<int:id>", methods=["GET", "POST"])
def edit_fee(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    fee = Fees.get_fee(id)
    students = Student.get_all_students()

    if request.method == "POST":

        student_id = request.form["student_id"]

        total_fees = float(request.form["total_fees"])
        paid_amount = float(request.form["paid_amount"])

        balance = total_fees - paid_amount

        payment_date = request.form["payment_date"]
        payment_mode = request.form["payment_mode"]
        remarks = request.form["remarks"]

        Fees.update_fee(
            id,
            student_id,
            total_fees,
            paid_amount,
            balance,
            payment_date,
            payment_mode,
            remarks
        )

        flash("Fees Updated Successfully", "success")

        return redirect(url_for("fees.fees"))

    return render_template(
        "edit_fees.html",
        fee=fee,
        students=students
    )


# ==========================================
# Delete Fees
# ==========================================
@fees_bp.route("/fees/delete/<int:id>")
def delete_fee(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    Fees.delete_fee(id)

    flash("Fees Deleted Successfully", "danger")

    return redirect(url_for("fees.fees"))
# ==========================================
# Student Fees Details
# ==========================================

@fees_bp.route("/fees/student/<int:id>")
def student_fees(id):

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    student = Student.get_student(id)

    fee = Fees.get_student_fees(id)

    return render_template(
        "student_fees.html",
        student=student,
        fee=fee
    )