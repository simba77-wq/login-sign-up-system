import sqlite3
import os
import time

database = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.db')
Error = None

def connect():
    return sqlite3.Connection(database)

def record_error(error):
    global Error
    Error = error

def error_reset():
    global Error
    Error = None

def create_database():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            User TEXT NOT NULL UNIQUE,
            UserID TEXT PRIMARY KEY,
            Password TEXT NOT NULL,
            FailedAttempts INTEGER NOT NULL DEFAULT 0,
            LockedUntil REAL NOT NULL DEFAULT 0
        )
    """)
    connection.commit()
    connection.close()

def create_account(username, userid, hashed_password):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("INSERT INTO users (User, UserID, Password) values(?,?,?)",
        (username,userid,hashed_password))
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return True

def get_user(username, userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users WHERE User = ? AND UserID = ?",
        (username, userid))
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        user = cursor.fetchone()
    finally:
        if connection:
            connection.close()
            error_reset()
    return user

def change_password(newPassword, userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("UPDATE users SET Password = ? WHERE UserID = ?", (newPassword, userid))
        updated = cursor.rowcount > 0
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return updated

def change_username(newUsername, userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("UPDATE users SET User = ? WHERE UserID = ?", (newUsername, userid))
        updated = cursor.rowcount > 0
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return updated

def find_user(userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users WHERE UserId = ?", (userid,))
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        user = cursor.fetchone()
    finally:
        if connection:
            connection.close()
            error_reset()
    return user

def delete_user(userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("DELETE FROM users WHERE UserId = ?", (userid,))
        updated = cursor.rowcount > 0
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return updated

def record_failure(userid, lock_seconds=60, max_attempts=5):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("UPDATE users SET FailedAttempts = FailedAttempts + 1 WHERE UserId = ?", (userid,))
        updated = cursor.rowcount > 0

        cursor.execute("UPDATE users SET LockedUntil = ? WHERE UserId = ? AND FailedAttempts >= ?", (time.time() + lock_seconds, userid, max_attempts,))
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return updated

def reset_failure(userid):
    connection = None
    try:
        connection = connect()
        cursor = connection.cursor()

        cursor.execute("UPDATE users SET FailedAttempts = 0, LockedUntil = 0 WHERE UserId = ?", (userid,))
        updated = cursor.rowcount > 0
    except sqlite3.Error as error:
        record_error(error)
        print(Error)
        return False
    else:
        connection.commit()
    finally:
        if connection:
            connection.close()
            error_reset()
    return updated
# /// FOR LATER USE \\\ #
# def sessionUser(insession, userid):
#     connection = connect()
#     cursor = connection.cursor()

#     cursor.execute("UPDATE users SET InSession = ? WHERE UserId = ?", (insession, userid))

#     connection.commit()
#     connection.close()
