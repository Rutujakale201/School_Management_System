from database.db import mysql


class Teacher:

    # ==========================================
    # Add Teacher
    # ==========================================
    @staticmethod
    def add_teacher(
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
    ):

        cursor = mysql.connection.cursor()

        query = """
        INSERT INTO teachers
        (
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

        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query, (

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

        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Get All Teachers
    # ==========================================
    @staticmethod
    def get_all_teachers():

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *
            FROM teachers
            ORDER BY id DESC
        """)

        teachers = cursor.fetchall()

        cursor.close()

        return teachers

    # ==========================================
    # Get Teacher By ID
    # ==========================================
    @staticmethod
    def get_teacher_by_id(teacher_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM teachers WHERE id=%s",
            (teacher_id,)
        )

        teacher = cursor.fetchone()

        cursor.close()

        return teacher

    # ==========================================
    # Update Teacher
    # ==========================================
    @staticmethod
    def update_teacher(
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
    ):

        cursor = mysql.connection.cursor()

        query = """
        UPDATE teachers

        SET

            teacher_id=%s,
            name=%s,
            gender=%s,
            qualification=%s,
            subject=%s,
            experience=%s,
            mobile=%s,
            email=%s,
            address=%s,
            photo=%s,
            joining_date=%s,
            salary=%s

        WHERE id=%s
        """

        cursor.execute(query, (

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
            salary,
            id

        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Delete Teacher
    # ==========================================
    @staticmethod
    def delete_teacher(id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "DELETE FROM teachers WHERE id=%s",
            (id,)
        )

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Total Teachers
    # ==========================================
    @staticmethod
    def total_teachers():

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM teachers"
        )

        total = cursor.fetchone()[0]

        cursor.close()

        return total

    # ==========================================
    # Search Teacher
    # ==========================================
    @staticmethod
    def search_teacher(keyword):

        cursor = mysql.connection.cursor()

        query = """
        SELECT *
        FROM teachers
        WHERE
            teacher_id LIKE %s
            OR name LIKE %s
            OR subject LIKE %s
            OR qualification LIKE %s
            OR email LIKE %s
        """

        value = "%" + keyword + "%"

        cursor.execute(query, (

            value,
            value,
            value,
            value,
            value

        ))

        teachers = cursor.fetchall()

        cursor.close()

        return teachers