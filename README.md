# Login and sign-up project (V1.0.0)

Used in Python 3.14

To run it all you need to do is run the terminal or do python main.py in the designated folder.

## REQUIREMENTS: 

bcrypt, pillow, customtkinter

do pip install -r -requirements.txt

## OPTIONAL: 

VSCode SQLite database lookup from alexcvzz.

## DESCRIPTION:

This is an account log in and sign up project built with customtkinter and SQLite3

Before I started this project, I made a terminal based login/sign up system with sqlite3 and bcrypt. I decided to expand on this project adding GUIs with customtkinter, session-handling, stopping brute-forcing attempts by locking out users from 5 failed attempts, error-handling with sqlite3 by recording errors and printing it to the terminal and more.

Screenshots:
## Some of the basics in the project:
![
    Main menu
](screenshots/mainmenu.png)

This is what you would expect from when you first run the app, a main menu with two options to either login/signup

![
    Registering account success
](screenshots/creationsuccess.png)

After registering the account with the correct conditions this is the message that is shown after the succession.

Passwords can only be written in ASCII.

![
    User Dashboard
](screenshots/dashboard.png)

This is what to expect after logging in, on the left side its all your account settings you can either: Change your password, Change your user, Logout or Delete your account. On the right side it shows your account information, The password does not appear there but your username and userid does. The UserID is hidden at first, but you can press reveal to show your UserID for 5 seconds.

![
    Delete account screenshot
](screenshots/deleteaccount.png)

The delete account option has a confirmation window if a person had a scenario where they have changed their mind.

## Some of the security measures
![
    Database view
](screenshots/databasepasswords.png)

This is how passwords are stored in the database, these are hashed passwords and given unique salts through bcrypt, Plain-text passwords are encoded into bytes and then are hashed with bcrypt and sent to the database for a layer of security

![
    Min character limit for passwords and usernames
](screenshots/register.png)

Passwords have a character minimum and limit, this is so users cannot store large amounts of character data into the database, and on top of it bcrypt cannot store bytes over 72 bytes otherwise it would cause the program to hit an error stopping the database from storing the password. This is similar for Usernames but only by a design choice, not a byte limit.

![
    Brute-forcing
](screenshots/bruteforceattempt.png)

If you get a password wrong over 5 times the program will lock you from attempting to login the same account for 60 seconds, this happens through the database with two values, FailedAttempts tracks how many failed attempts the account has gone through, once it reaches 5 it puts a value in LockedUntil on how long they are locked out for. 

## Limitations:

Inefficient rate-limiting: The lockout is only valid when a proper UserID and Username is used when logging in, when somebody would try to login with an invalid UserID/Username they can continue spamming requests as much as they can without the program rate limiting them.

No Session Expiry: Sessions can be left open for days without the program tracking how long it has been open for so the session can stay on forever.

This project was only tested on Windows, so there is a possible chance it may be incompatible for other operating systems.

## V2 PLANS:

More advanced session handling

Admin accounts with their own dashboards
