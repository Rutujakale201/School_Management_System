from database.db import mysql


class Marks:

    # ==========================================
    # Add Marks
    # ==========================================
    @staticmethod
    def add_marks(
        student_id,
        subject,
        exam_type,
        max_marks,
        obtained_marks,
        grade,
        remarks,
        exam_date
    ):

        cursor = mysql.connection.cursor()

        sql = """
        INSERT INTO marks
        (
            student_id,
            subject,
            exam_type,
            max_marks,
            obtained_marks,
            grade,
            remarks,
            exam_date
        )

        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(sql, (

            student_id,
            subject,
            exam_type,
            max_marks,
            obtained_marks,
            grade,
            remarks,
            exam_date

        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Get All Marks
    # ==========================================
    @staticmethod
    def get_all_marks():

        cursor = mysql.connection.cursor()

        sql = """

        SELECT

            marks.id,

            students.roll_no,

            CONCAT(
                students.first_name,
                ' ',
                students.last_name
            ) AS student_name,

            marks.subject,

            marks.exam_type,

            marks.max_marks,

            marks.obtained_marks,

            marks.grade,

            marks.exam_date

        FROM marks

        INNER JOIN students

        ON marks.student_id = students.id

        ORDER BY students.roll_no ASC

        """

        cursor.execute(sql)

        records = cursor.fetchall()

        cursor.close()

        return records
        # ==========================================
    # Get Marks By ID
    # ==========================================
    @staticmethod
    def get_marks(mark_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM marks WHERE id=%s",
            (mark_id,)
        )

        mark = cursor.fetchone()

        cursor.close()

        return mark


    # ==========================================
    # Update Marks
    # ==========================================
    @staticmethod
    def update_marks(
        mark_id,
        student_id,
        subject,
        exam_type,
        max_marks,
        obtained_marks,
        grade,
        remarks,
        exam_date
    ):

        cursor = mysql.connection.cursor()

        sql = """
        UPDATE marks

        SET

            student_id=%s,
            subject=%s,
            exam_type=%s,
            max_marks=%s,
            obtained_marks=%s,
            grade=%s,
            remarks=%s,
            exam_date=%s

        WHERE id=%s
        """

        cursor.execute(sql, (

            student_id,
            subject,
            exam_type,
            max_marks,
            obtained_marks,
            grade,
            remarks,
            exam_date,
            mark_id

        ))

        mysql.connection.commit()

        cursor.close()


    # ==========================================
    # Delete Marks
    # ==========================================
    @staticmethod
    def delete_marks(mark_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "DELETE FROM marks WHERE id=%s",
            (mark_id,)
        )

        mysql.connection.commit()

        cursor.close()


    # ==========================================
    # Student Result
    # ==========================================
    @staticmethod
    def student_result(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute("""

            SELECT *

            FROM marks

            WHERE student_id=%s

            ORDER BY exam_date DESC

        """, (student_id,))

        result = cursor.fetchall()

        cursor.close()

        return result
        # ==========================================
    # Total Marks
    # ==========================================
    @staticmethod
    def total_marks(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute("""

            SELECT

                SUM(obtained_marks)

            FROM marks

            WHERE student_id=%s

        """, (student_id,))

        total = cursor.fetchone()

        cursor.close()

        if total and total[0] is not None:
            return total[0]

        return 0


    # ==========================================
    # Maximum Marks
    # ==========================================
    @staticmethod
    def maximum_marks(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute("""

            SELECT

                SUM(max_marks)

            FROM marks

            WHERE student_id=%s

        """, (student_id,))

        total = cursor.fetchone()

        cursor.close()

        if total and total[0] is not None:
            return total[0]

        return 0


    # ==========================================
    # Percentage
    # ==========================================
    @staticmethod
    def percentage(student_id):

        total = Marks.total_marks(student_id)

        maximum = Marks.maximum_marks(student_id)

        if maximum == 0:
            return 0

        return round((total / maximum) * 100, 2)


    # ==========================================
    # Grade
    # ==========================================
    @staticmethod
    def calculate_grade(percentage):

        if percentage >= 90:
            return "A+"

        elif percentage >= 80:
            return "A"

        elif percentage >= 70:
            return "B+"

        elif percentage >= 60:
            return "B"

        elif percentage >= 50:
            return "C"

        elif percentage >= 35:
            return "D"

        return "F"


    # ==========================================
    # Subject Wise Report
    # ==========================================
    @staticmethod
    def subject_report(subject):

        cursor = mysql.connection.cursor()

        cursor.execute("""

            SELECT *

            FROM marks

            WHERE subject=%s

        """, (subject,))

        records = cursor.fetchall()

        cursor.close()

        return records
        # ==========================================
    # Get Student Marks
    # ==========================================
    @staticmethod
    def get_student_marks(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM marks
            WHERE student_id=%s
            ORDER BY exam_date DESC
            """,
            (student_id,)
        )

        marks = cursor.fetchall()

        cursor.close()

        return marks