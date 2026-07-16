from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user import User
from database.db import mysql

auth_bp = Blueprint("auth", __name__)


# =====================================
# Admin Login
# =====================================
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # Fixed Admin Login
        if username == "admin" and password == "admin123":

            session["admin"] = "admin"

            flash("Admin Login Successful!", "success")

            return redirect(url_for("auth.dashboard"))

        else:

            flash("Invalid Admin Username or Password!", "danger")

    return render_template("login.html")


# =====================================
# Dashboard
# =====================================
@auth_bp.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    cursor = mysql.connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM teachers")
    total_teachers = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_teachers=total_teachers,
        total_attendance=total_attendance,
        total_users=total_users
    )


# =====================================
# Admin Profile
# =====================================
@auth_bp.route("/profile")
def profile():

    if "admin" not in session:
        return redirect(url_for("auth.login"))

    admin = {
        "id": 1,
        "name": "Administrator",
        "username": "admin",
        "email": "admin@school.com"
    }

    cursor = mysql.connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM teachers")
    total_teachers = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.close()

    return render_template(
        "admin_profile.html",
        user=admin,
        total_students=total_students,
        total_teachers=total_teachers,
        total_attendance=total_attendance,
        total_users=total_users
    )
# =====================================
# Logout
# =====================================
@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("Logged Out Successfully.", "success")

    return redirect(url_for("auth.login"))