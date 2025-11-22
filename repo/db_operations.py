import os
import mysql.connector
from service.constants import *


# #database configuration
# HOST = "localhost"
# USER = "root"
# PASSWORD = "Chandu@123"
# DATABASE = "flm_bms"

# # MAIL CREDENTIALS
# SENDERMAIL = 'python.suport.training@gmail.com'
# MAILPASS = 'Python@123'



def db_connect():
    """Establish a connection to the MySQL database."""
    try:
        print("in try to connect db")
        conn = mysql.connector.connect(
            host='localhost',
            user="root",
            password="Gowtham@1999",
            database="flm_bms"
        )
        print("connection successfull")
        return conn
    except mysql.connector.Error as err:
        print("[-] Database Connection Error:", err)
        return None


def insert_data(table_name, **kwargs):
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Insert operation aborted.")
        return
    cursor = conn.cursor()
    try:
        if table_name == "flm_users":
            sql = ("INSERT INTO flm_users (first_name, last_name, email, dob, salt, password) "
                   "VALUES (%(first_name)s, %(last_name)s, %(email)s, %(dob)s, %(salt)s, %(password)s)")
        elif table_name == "flm_accounts":
            sql = ("INSERT INTO flm_accounts (user_id, account_number, balance, is_active) "
                   "VALUES (%(user_id)s, %(account_number)s, %(balance)s, %(is_active)s)")
        elif table_name == "flm_transactions":
            sql = ("INSERT INTO flm_transactions (user_id, account_id, amount, from_account, to_account, date, trans_type) "
                   "VALUES (%(user_id)s, %(account_id)s, %(amount)s, %(from_account)s, %(to_account)s, NOW(), %(trans_type)s)")
        else:
            raise ValueError("Invalid table name")

        cursor.execute(sql, kwargs)
        conn.commit()

    except mysql.connector.Error as err:
        print("[-] Error inserting data:", err)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


def fetch_data(table_name, **kwargs):
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Fetch operation aborted.")
        return []

    cursor = conn.cursor()
    try:
        base_sql = f"SELECT * FROM {table_name}"
        filters = " AND ".join([f"{key}=%({key})s" for key in kwargs])
        sql = f"{base_sql} WHERE {filters}" if filters else base_sql
        cursor.execute(sql, kwargs)
        return cursor.fetchall()
    except mysql.connector.Error as err:
        print("[-] Error fetching data:", err)
        return []
    finally:
        cursor.close()
        conn.close()

import mysql.connector

def execute_sql_file(file_path):
    """Execute all SQL statements from a file."""
    print("flm_accounts connected")
    file_path=r"C:\Users\padhu\Downloads\FLM_Bank_Updated\FLM Bank\FLM_Banking\com\DB_Queries.txt"
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. SQL file execution aborted.")
        return

    cursor = conn.cursor()
    try:
        with open(file_path, "r") as f:
            sql_commands = f.read()

        # Split statements by semicolon and execute each
        for command in sql_commands.split(";"):
            command = command.strip()
            if command:
                cursor.execute(command)
                print(f"[+] Executed: {command.splitlines()[0]} ...")

        conn.commit()
        print("[+] All SQL commands executed successfully.")
    except Exception as e:
        print("[-] Error executing SQL file:", e)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()

def fetch_column_data(table_name, column_name):
    # Step 1: Ensure tables exist by executing DB_Queries.txt
    try:
        execute_sql_file("DB_Queries.txt")
        file_path = r"C:\Users\padhu\Downloads\FLM_Bank_Updated\FLM Bank\FLM_Banking\com\DB_Queries.txt"
        print("Executing SQL file:", file_path)
        execute_sql_file(file_path)
    except Exception as e:
        print("error")
        print("[-] Could not ensure table creation:", e)

    # Step 2: Continue with fetching data
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Fetch column operation aborted.")
        return []

    cursor = conn.cursor()
    try:
        print("in try block in fetching column data method")
        sql = f"SELECT {column_name} FROM {table_name}"
        print("fetching tht data:flm_culomn_data")
        print("Executing SQL:", sql)
        cursor.execute(sql)
        results = cursor.fetchall()
        return [row[0] for row in results]
    except mysql.connector.Error as err:
        print("[-] Error fetching column data:", err)
        return []
    finally:
        cursor.close()
        conn.close()



# def fetch_column_data(table_name, column_name):
#     conn = db_connect()
#     if conn is None:
#         print("[-] Cannot connect to database. Fetch column operation aborted.")
#         return []

#     cursor = conn.cursor()
#     try:
#         print("in try block in fetcing coolumn data method")
#         sql = f"SELECT {column_name} FROM {table_name}"
#         print("sql")
#         cursor.execute(sql)
#         print("after curosor ")
#         results = cursor.fetchall()
#         print("reslt ")
#         return [row[0] for row in results]
#     except mysql.connector.Error as err:
#         print("in except block")
#         print("[-] Error fetching column data:", err)
#         return []
#     finally:
#         cursor.close()
#         conn.close()


def update_data(table_name, values, conditions):
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Update operation aborted.")
        return

    cursor = conn.cursor()
    try:
        set_clause = ", ".join([f"{key}=%({key})s" for key in values])
        where_clause = " AND ".join([f"{key}=%({key})s" for key in conditions])
        sql = f"UPDATE {table_name} SET {set_clause} WHERE {where_clause}"
        params = {**values, **conditions}
        cursor.execute(sql, params)
        conn.commit()
    except mysql.connector.Error as err:
        print("[-] Error updating data:", err)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


def delete_data(table_name, conditions):
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Delete operation aborted.")
        return

    cursor = conn.cursor()
    try:
        where_clause = " AND ".join([f"{key}=%({key})s" for key in conditions])
        sql = f"DELETE FROM {table_name} WHERE {where_clause}"
        cursor.execute(sql, conditions)
        conn.commit()
    except mysql.connector.Error as err:
        print("[-] Error deleting data:", err)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


def update_last_login_by_email(user_mail):
    conn = db_connect()
    if conn is None:
        print("[-] Cannot connect to database. Cannot update last login.")
        return

    cursor = conn.cursor()
    try:
        sql = "UPDATE flm_users SET lastlogin_date = NOW() WHERE email = %s"
        cursor.execute(sql, (user_mail,))
        conn.commit()
    except mysql.connector.Error as err:
        print("[-] Error updating last login:", err)
        conn.rollback()
    finally:
        cursor.close()
        conn.close()

