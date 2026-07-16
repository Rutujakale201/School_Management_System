from database.db import mysql


class Student:

    # =====================================
    # Add Student
    # =====================================
    @staticmethod
    def add_student(
        roll_no,
        admission_no,
        first_name,
        last_name,
        gender,
        dob,
        class_name,
        division,
        father_name,
        mother_name,
        parent_mobile,
        student_mobile,
        email,
        username,
        password,
        address,
        photo,
        admission_date
    ):

        cursor = mysql.connection.cursor()

        sql = """
        INSERT INTO students
        (
            roll_no,
            admission_no,
            first_name,
            last_name,
            gender,
            dob,
            class,
            division,
            father_name,
            mother_name,
            parent_mobile,
            student_mobile,
            email,
            username,
            password,
            address,
            photo,
            admission_date
        )

        VALUES
        (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s
        )
        """

        values = (
            roll_no,
            admission_no,
            first_name,
            last_name,
            gender,
            dob,
            class_name,
            division,
            father_name,
            mother_name,
            parent_mobile,
            student_mobile,
            email,
            username,
            password,
            address,
            photo,
            admission_date
        )

        cursor.execute(sql, values)

        mysql.connection.commit()

        cursor.close()


    # =====================================
    # Get All Students
    # =====================================
    @staticmethod
    def get_all_students():

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *
            FROM students
            ORDER BY roll_no ASC
        """)

        students = cursor.fetchall()

        cursor.close()

        return students


    # =====================================
    # Get Student By ID
    # =====================================
    @staticmethod
    def get_student(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE id=%s",
            (student_id,)
        )

        student = cursor.fetchone()

        cursor.close()

        return student


    # =====================================
    # Search Student By Roll Number
    # =====================================
    @staticmethod
    def search_roll(roll_no):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE roll_no=%s",
            (roll_no,)
        )

        student = cursor.fetchone()

        cursor.close()

        return student
        # =====================================
    # Update Student
    # =====================================
    @staticmethod
    def update_student(
        student_id,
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
    ):

        cursor = mysql.connection.cursor()

        sql = """
        UPDATE students
        SET
            roll_no=%s,
            admission_no=%s,
            first_name=%s,
            last_name=%s,
            gender=%s,
            dob=%s,
            class=%s,
            division=%s,
            father_name=%s,
            mother_name=%s,
            parent_mobile=%s,
            student_mobile=%s,
            email=%s,
            address=%s
        WHERE id=%s
        """

        values = (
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
            address,
            student_id
        )

        cursor.execute(sql, values)

        mysql.connection.commit()

        cursor.close()


    # =====================================
    # Update Student Photo
    # =====================================
    @staticmethod
    def update_photo(student_id, photo):

        cursor = mysql.connection.cursor()

        cursor.execute(
            """
            UPDATE students
            SET photo=%s
            WHERE id=%s
            """,
            (photo, student_id)
        )

        mysql.connection.commit()

        cursor.close()


    # =====================================
    # Delete Student
    # =====================================
    @staticmethod
    def delete_student(student_id):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id=%s",
            (student_id,)
        )

        mysql.connection.commit()

        cursor.close()


    # =====================================
    # Total Students
    # =====================================
    @staticmethod
    def total_students():

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM students"
        )

        total = cursor.fetchone()[0]

        cursor.close()

        return total
        # =====================================
    # Check Roll Number Exists
    # =====================================
    @staticmethod
    def check_roll_no(roll_no):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE roll_no=%s",
            (roll_no,)
        )

        student = cursor.fetchone()

        cursor.close()

        return student


    # =====================================
    # Check Admission Number Exists
    # =====================================
    @staticmethod
    def check_admission_no(admission_no):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE admission_no=%s",
            (admission_no,)
        )

        student = cursor.fetchone()

        cursor.close()

        return student


    # =====================================
    # Search Student By Name
    # =====================================
    @staticmethod
    def search_name(name):

        cursor = mysql.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM students
            WHERE first_name LIKE %s
            OR last_name LIKE %s
            ORDER BY roll_no ASC
            """,
            ('%' + name + '%', '%' + name + '%')
        )

        students = cursor.fetchall()

        cursor.close()

        return students


    # =====================================
    # Student Login
    # =====================================
    @staticmethod
    def student_login(username, password):

        cursor = mysql.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM students
            WHERE username=%s
            AND password=%s
            """,
            (username, password)
        )

        student = cursor.fetchone()

        cursor.close()

        return student


    # =====================================
    # Get Student By Username
    # =====================================
    @staticmethod
    def get_student_by_username(username):

        cursor = mysql.connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE username=%s",
            (username,)
        )

        student = cursor.fetchone()

        cursor.close()

        return student
    
        # =====================================
    # Get Student By Photo
    # =====================================
    @staticmethod
    def get_student_by_photo(photo):

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *
            FROM students
            WHERE photo=%s
        """, (photo,))

        student = cursor.fetchone()

        cursor.close()

        return student
    