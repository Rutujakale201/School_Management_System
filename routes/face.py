from flask import Blueprint, render_template, redirect, url_for, flash, Response
from models.face_recognition import FaceRecognition

face_bp = Blueprint("face", __name__)


# ==========================================
# Face Attendance Page
# ==========================================
@face_bp.route("/face-attendance")
def face_attendance():
    return render_template("face_attendance.html")


# ==========================================
# Live Camera
# ==========================================
@face_bp.route("/video_feed")
def video_feed():

    return Response(
        FaceRecognition.generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# ==========================================
# Start Face Attendance
# ==========================================
@face_bp.route("/start-face-attendance")
def start_face_attendance():

    try:

        FaceRecognition.start_attendance()

        flash(
            "Face Attendance Completed Successfully.",
            "success"
        )

    except Exception as e:

        flash(str(e), "danger")

    return redirect(
        url_for("attendance.attendance")
    )


# ==========================================
# Generate Encodings
# ==========================================
@face_bp.route("/generate-face-encoding")
def generate_face_encoding():

    try:

        FaceRecognition.generate_encodings()

        flash(
            "Face Encoding Generated Successfully.",
            "success"
        )

    except Exception as e:

        flash(str(e), "danger")

    return redirect(
        url_for("face.face_attendance")
    )