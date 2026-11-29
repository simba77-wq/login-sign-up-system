import string
import database
import bcrypt
import secrets
import time

MAX_PASSWORD_BYTES = 72 
MAX_USERNAME_LENGTH = 24
MIN_PASSWORD_BYTES = 8
MIN_USERNAME_LENGTH = 3



def random_id(length):
    return ''.join(secrets.choice(string.ascii_letters) for x in range (length)) # Cryptographically randomises UserID's using python secrets

def to_bytes(value): # Converts strings to bytes
    if isinstance(value, str):
        return value.encode("utf-8")
    return value

def password_matches(password, stored_hash):
    password = to_bytes(password)
    stored_hash = to_bytes(stored_hash)

    if len(password) > MAX_PASSWORD_BYTES: # bcrypt raises ValueError on anything over 72 bytes. No stored password can be that long.
        return False

    return bcrypt.checkpw(password, stored_hash)

def verify_password(userid, password):
    user = database.find_user(userid)

    if not user:
        return False

    return password_matches(password, user[2])

# Functions that can fail for different reasons return (True, value) or (False, message)
def create_account(username, password):
    username = username.strip()

    if not password.isascii():
        return False, "Please only use standard characters for your password."

    password = to_bytes(password)

    if not username or not password.strip():
        return False, "Field(s) cannot be empty!"

    if len(password) > MAX_PASSWORD_BYTES:
        return False, "Password is too long! Keep it under 72 characters."

    if len(password) < MIN_PASSWORD_BYTES:
        return False, "Password is too short!, Passwords should be 8-72 characters long."

    if len(username) < MIN_USERNAME_LENGTH:
        return False, "Username is too short!, Usernames should be 3-24 characters long."

    if len(username) > MAX_USERNAME_LENGTH:
        return False, "Username is too long! Keep it under 24 characters."

    userid = random_id(12)

    hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())

    if not database.create_account(username, userid, hashed_password):
        return False, "Could not create the account. That username may already be taken."

    return True, userid


def login(username, userid, password):
    user = database.get_user(username, userid)

    if not user:
        return False

    if user[4] > time.time():
        return False

    return password_matches(password, user[2])


def change_password(newPassword, userid, password):
    user = database.find_user(userid)

    if not user:
        return False, "Account not found."

    if not newPassword.isascii():
        return False, "Please only use standard characters for your password."

    newPassword = to_bytes(newPassword)

    if not newPassword.strip():
        return False, "Fields cannot be empty!"

    if len(newPassword) > MAX_PASSWORD_BYTES:
        return False, "New password is too long! Keep it under 72 characters."

    if len(newPassword) < MIN_PASSWORD_BYTES:
        return False, "New password is too short! Passwords should be 8-72 characters long."

    if not password_matches(password, user[2]):
        return False, "Current password is incorrect."

    if password_matches(newPassword, user[2]):
        return False, "Your new password must be different from your current one."

    hashed_password = bcrypt.hashpw(newPassword, bcrypt.gensalt())

    if not database.change_password(hashed_password, userid):
        return False, "Could not update your password. Please try again."

    return True, "Password successfully changed, Log in again!"

def change_username(newUsername, userid, password):
    user = database.find_user(userid)

    username = user[0]

    if not user:
        return False, "Account not found."

    newUsername = newUsername.strip()

    if not newUsername:
        return False, "Username cannot be empty!"

    if not password_matches(password, user[2]):
        return False, "Current password is incorrect."

    if newUsername == user[0]:
        return False, "That is already your username."

    if len(newUsername) < MIN_USERNAME_LENGTH:
        return False, "Username is too short!, Usernames should be 3-24 characters long."

    if len(username) > MAX_USERNAME_LENGTH:
        return False, "Username is too long! Keep it under 24 characters."

    if not database.change_username(newUsername, userid):
        return False, "Could not change your username. It may already be taken."

    return True, "Username successfully changed, Log in again!"

def delete_user(userid):
    user = database.find_user(userid)

    if not user:
        return False, "Account not found."

    if not database.delete_user(userid):
        return False, "Could not delete your account. Please try again."

    return True, "Account deleted."
