from database.db import mysql


class Fees:

    # ==========================================
    # Add Fees
    # ==========================================
    @staticmethod
    def add_fees(
        student_id,
        total_fees,
        paid_amount,
        balance,
        payment_date,
        payment_mode,
        remarks
    ):

        cursor = mysql.connection.cursor()

        sql = """
        INSERT INTO fees
        (
            student_id,
            total_fees,
            paid_amount,
            balance,
            payment_date,
            payment_mode,
            remarks
        )

        VALUES
        (%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(sql, (

            student_id,
            total_fees,
            paid_amount,
            balance,
            payment_date,
            payment_mode,
            remarks

        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Get All Fees
    # ==========================================
        # ==========================================
    # Get All Fees
    # ==========================================
    @staticmethod
    def get_all_fees():

        cursor = mysql.connection.cursor()

        sql = """
        SELECT

            fees.id,
            fees.student_id,

            students.roll_no,

            CONCAT(
                students.first_name,
                ' ',
                students.last_name
            ) AS student_name,

            fees.total_fees,
            fees.paid_amount,
            fees.balance,
            fees.payment_date,
            fees.payment_mode

        FROM fees

        INNER JOIN students
        ON fees.student_id = students.id

        ORDER BY fees.id DESC
        """

        cursor.execute(sql)

        data = cursor.fetchall()

        cursor.close()

        return data
    # ==========================================
    # Get Fees By ID
    # ==========================================
    @staticmethod
    def get_fee(fee_id):

        cursor = mysql.connection.cursor()

        cursor.execute(

            "SELECT * FROM fees WHERE id=%s",

            (fee_id,)

        )

        fee = cursor.fetchone()

        cursor.close()

        return fee

    # ==========================================
    # Update Fees
    # ==========================================
    @staticmethod
    def update_fee(

        fee_id,
        student_id,
        total_fees,
        paid_amount,
        balance,
        payment_date,
        payment_mode,
        remarks

    ):

        cursor = mysql.connection.cursor()

        sql = """
        UPDATE fees

        SET

            student_id=%s,
            total_fees=%s,
            paid_amount=%s,
            balance=%s,
            payment_date=%s,
            payment_mode=%s,
            remarks=%s

        WHERE id=%s
        """

        cursor.execute(sql, (

            student_id,
            total_fees,
            paid_amount,
            balance,
            payment_date,
            payment_mode,
            remarks,
            fee_id

        ))

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Delete Fees
    # ==========================================
    @staticmethod
    def delete_fee(fee_id):

        cursor = mysql.connection.cursor()

        cursor.execute(

            "DELETE FROM fees WHERE id=%s",

            (fee_id,)

        )

        mysql.connection.commit()

        cursor.close()

    # ==========================================
    # Total Fees Records
    # ==========================================
    @staticmethod
    def total_fees():

        cursor = mysql.connection.cursor()

        cursor.execute(

            "SELECT COUNT(*) FROM fees"

        )

        total = cursor.fetchone()[0]

        cursor.close()

        return total
        # ==========================================
    # Get Student Fees
    # ==========================================
    @staticmethod
    def get_student_fees(student_id):

        cursor = mysql.connection.cursor()

        sql = """
        SELECT *

        FROM fees

        WHERE student_id=%s

        ORDER BY payment_date DESC
        """

        cursor.execute(sql, (student_id,))

        fee = cursor.fetchall()

        cursor.close()

        return fee