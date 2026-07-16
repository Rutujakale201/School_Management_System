from database.db import mysql


class Attendance:

    # ==========================================
    # Add Attendance
    # ==========================================
    @staticmethod
    def add_attendance(student_id, attendance_date, status, remarks=""):

        cursor = mysql.connection.cursor()

        sql = """
        INSERT INTO attendance
        (
            student_id,
            attendance_date,
            status,
            remarks
        )
        VALUES
        (%s,%s,%s,%s)
        """

        cursor.execute(sql, (
            student_id,
            attendance_date,
            status,
            remarks
        ))

        mysql.connection.commit()
        cursor.close()

    # ==========================================
    # Check Attendance Already Exists
    # ==========================================
    @staticmethod
    def check_attendance(student_id, attendance_date):

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *
            FROM attendance
            WHERE student_id=%s
            AND attendance_date=%s
        """, (student_id, attendance_date))

        attendance = cursor.fetchone()

        cursor.close()

        return attendance

    # ==========================================
    # Get All Attendance
    # ==========================================
    @staticmethod
    def get_all_attendance():

        cursor = mysql.connection.cursor()

        sql = """
        SELECT

            attendance.id,

            students.roll_no,

            CONCAT(
                students.first_name,
                ' ',
                students.last_name
            ) AS student_name,

            attendance.attendance_date,

            attendance.status,

            attendance.remarks

        FROM attendance

        INNER JOIN students

        ON attendance.student_id = students.id

        ORDER BY attendance.attendance_date DESC,
                 students.roll_no ASC
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        cursor.close()

        return records

    # ==========================================
    # Get Attendance By ID
    # ==========================================
    @staticmethod
    def get_attendance(attendance_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM attendance WHERE id=%s",
            (attendance_id,)
        )

        attendance = cursor.fetchone()

        cursor.close()

        return attendance

    # ==========================================
    # Update Attendance
    # ==========================================
    @staticmethod
    def update_attendance(
        attendance_id,
        student_id,
        attendance_date,
        status,
        remarks=""
    ):

        cursor = mysql.connection.cursor()

        sql = """
        UPDATE attendance

        SET

            student_id=%s,
            attendance_date=%s,
            status=%s,
            remarks=%s

        WHERE id=%s
        """

        cursor.execute(sql, (
            student_id,
            attendance_date,
            status,
            remarks,
            attendance_id
        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Delete Attendance
    # ==========================================
    @staticmethod
    def delete_attendance(attendance_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "DELETE FROM attendance WHERE id=%s",
            (attendance_id,)
        )

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Student Attendance History
    # ==========================================
    @staticmethod
    def student_history(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *

            FROM attendance

            WHERE student_id=%s

            ORDER BY attendance_date DESC
        """, (student_id,))

        history = cursor.fetchall()

        cursor.close()

        return history

    # ==========================================
    # Monthly Attendance Report
    # ==========================================
    @staticmethod
    def monthly_report(student_id, month=None, year=None):

        cursor = mysql.connection.cursor()

        if month and year:

            cursor.execute("""
                SELECT *

                FROM attendance

                WHERE student_id=%s
                AND MONTH(attendance_date)=%s
                AND YEAR(attendance_date)=%s

                ORDER BY attendance_date
            """, (student_id, month, year))

        else:

            cursor.execute("""
                SELECT *

                FROM attendance

                WHERE student_id=%s

                ORDER BY attendance_date DESC
            """, (student_id,))

        report = cursor.fetchall()

        cursor.close()

        return report

    # ==========================================
    # Attendance Percentage
    # ==========================================
    @staticmethod
    def attendance_percentage(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM attendance
            WHERE student_id=%s
        """, (student_id,))

        total = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM attendance
            WHERE student_id=%s
            AND status='Present'
        """, (student_id,))

        present = cursor.fetchone()[0]

        cursor.close()

        if total == 0:
            return 0

        return round((present / total) * 100, 2)

    # ==========================================
    # Today's Attendance
    # ==========================================
    @staticmethod
    def today_attendance(today):

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT

                attendance.id,

                students.roll_no,

                CONCAT(
                    students.first_name,
                    ' ',
                    students.last_name
                ) AS student_name,

                attendance.status

            FROM attendance

            INNER JOIN students

            ON attendance.student_id = students.id

            WHERE attendance.attendance_date=%s

            ORDER BY students.roll_no
        """, (today,))

        attendance = cursor.fetchall()

        cursor.close()

        return attendance

    # ==========================================
    # Total Present
    # ==========================================
    @staticmethod
    def total_present():

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM attendance
            WHERE status='Present'
        """)

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    # ==========================================
    # Total Absent
    # ==========================================
    @staticmethod
    def total_absent():

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM attendance
            WHERE status='Absent'
        """)

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    # ==========================================
    # Total Attendance Records
    # ==========================================
    @staticmethod
    def total_attendance():

        cursor = mysql.connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM attendance")

        total = cursor.fetchone()[0]

        cursor.close()

        return total
        # ==========================================
    # Total Attendance Records
    # ==========================================
    @staticmethod
    def total_attendance():

        cursor = mysql.connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM attendance")

        total = cursor.fetchone()[0]

        cursor.close()

        return total
    
  # ==========================================
# Today's Present Students
# ==========================================
@staticmethod
def today_present(today):

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance_date=%s
        AND status='Present'
    """, (today,))

    total = cursor.fetchone()[0]

    cursor.close()

    return total


# ==========================================
# Today's Absent Students
# ==========================================
@staticmethod
def today_absent(today):

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance_date=%s
        AND status='Absent'
    """, (today,))

    total = cursor.fetchone()[0]

    cursor.close()

    return total


# ==========================================
# Today's Total Attendance
# ==========================================
@staticmethod
def today_total(today):

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance_date=%s
    """, (today,))

    total = cursor.fetchone()[0]

    cursor.close()

    return total  