SessionUser = None

def create_session(username, userid):
    global SessionUser

    SessionUser = {
        "username": username,
        "userid": userid
    } # Establishes the SessionUser

def clear_session(): # When the user logs out/a sudden close on the account window the session is cleared
    global SessionUser

    SessionUser = None

def check_session():
    if not SessionUser:
        return False
    else:
        return SessionUser