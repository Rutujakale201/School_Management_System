
from database.db import mysql


class User:

    # -----------------------------
    # Login User
    # -----------------------------
    @staticmethod
    def login(username, password):

        cursor = mysql.connection.cursor()

        query = """
            SELECT *
            FROM users
            WHERE username=%s
            AND password=%s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()

        return user


    # -----------------------------
    # Register User
    # -----------------------------
    @staticmethod
    def register(name, username, email, password):

        cursor = mysql.connection.cursor()

        query = """
            INSERT INTO users
            (name, username, email, password)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (
            name,
            username,
            email,
            password
        ))

        mysql.connection.commit()

        cursor.close()


    # -----------------------------
    # Get User By ID
    # -----------------------------
    @staticmethod
    def get_user_by_id(user_id):

        cursor = mysql.connection.cursor()

        query = """
            SELECT *
            FROM users
            WHERE id=%s
        """

        cursor.execute(query, (user_id,))

        user = cursor.fetchone()

        cursor.close()

        return user


    # -----------------------------
    # Get User By Username
    # -----------------------------
    @staticmethod
    def get_user_by_username(username):

        cursor = mysql.connection.cursor()

        query = """
            SELECT *
            FROM users
            WHERE username=%s
        """

        cursor.execute(query, (username,))

        user = cursor.fetchone()

        cursor.close()

        return user


    # -----------------------------
    # Get User By Email
    # -----------------------------
    @staticmethod
    def get_user_by_email(email):

        cursor = mysql.connection.cursor()

        query = """
            SELECT *
            FROM users
            WHERE email=%s
        """

        cursor.execute(query, (email,))

        user = cursor.fetchone()

        cursor.close()

        return user


    # -----------------------------
    # Change Password
    # -----------------------------
    @staticmethod
    def change_password(user_id, new_password):

        cursor = mysql.connection.cursor()

        query = """
            UPDATE users
            SET password=%s
            WHERE id=%s
        """

        cursor.execute(query, (
            new_password,
            user_id
        ))

        mysql.connection.commit()

        cursor.close()


    # -----------------------------
    # Update Profile
    # -----------------------------
    @staticmethod
    def update_profile(user_id, name, username, email):

        cursor = mysql.connection.cursor()

        query = """
            UPDATE users
            SET
                name=%s,
                username=%s,
                email=%s
            WHERE id=%s
        """

        cursor.execute(query, (
            name,
            username,
            email,
            user_id
        ))

        mysql.connection.commit()

        cursor.close()


    # -----------------------------
    # Delete User
    # -----------------------------
    @staticmethod
    def delete_user(user_id):

        cursor = mysql.connection.cursor()

        query = """
            DELETE FROM users
            WHERE id=%s
        """

        cursor.execute(query, (user_id,))

        mysql.connection.commit()

        cursor.close()


    # -----------------------------
    # Get All Users
    # -----------------------------
    @staticmethod
    def get_all_users():

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT *
            FROM users
            ORDER BY id DESC
        """)

        users = cursor.fetchall()

        cursor.close()

        return users


    # -----------------------------
    # Total Users
    # -----------------------------
    @staticmethod
    def total_users():

        cursor = mysql.connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM users")

        total = cursor.fetchone()[0]

        cursor.close()

        return total
    # =====================================
# Get User By ID
# =====================================

@staticmethod
def get_user_by_id(user_id):

    cursor = mysql.connection.cursor()

    cursor.execute(

        "SELECT * FROM users WHERE id=%s",

        (user_id,)

    )

    user = cursor.fetchone()

    cursor.close()

    return user
