import customtkinter as ctk
import auth
import database
from .dashboard import show_dashboard
import session
import widgets
import theme as t
import time

def show_login():
    class loginWindow(ctk.CTkToplevel):
        def __init__(self, *args, fg_color = None, **kwargs):
            super().__init__(*args, fg_color=fg_color, **kwargs)
            self.focus()
            self.resizable(False, False)

            self.title("Account Login")
            self.geometry("350x350")

            self.configure(fg_color=t.BACKGROUND)

            self.heading = ctk.CTkLabel(self, text="Account Login", font=(t.FONT, 23.5, "bold"))
            self.heading.pack(pady=5)

            self.username = widgets.make_field(self, "Username", icon="user.png")

            self.password = widgets.make_field(self, "Password", show="*", icon="lock.png")

            self.userid = widgets.make_field(self, "UserID", show="*", icon="lock.png")

            self.message = ctk.CTkLabel(self, text="", wraplength=300)
            self.message.pack(pady=1)

            loginButton = ctk.CTkButton(
                self,
                text="Login",
                command=self.login,
                fg_color=t.ACCENT,
                hover_color=t.ACCENT_HOVER
            )
            loginButton.pack(pady=20)

        def login(self):
            username = self.username.get()
            userid = self.userid.get()
            password = self.password.get()
            currentUser = database.find_user(userid)
            self.message.configure(text="")

            if not database.get_user(username, userid):
                self.message.configure(text="Login Unsuccessful.")
                return

            if session.check_session():
                self.message.configure(text="Session already exists. Please logout the current session and login again!")
                return 

            if currentUser[4] > time.time():
                seconds_left = int(currentUser[4] - time.time())
                self.message.configure(text=f"⚠️ Account is currently locked due to many failed attempts, you have {seconds_left} second(s) left until it has been unlocked.")
                return

            if currentUser[4] > 0:
                database.reset_failure(userid)

            if auth.login(username, userid, password):
                session.create_session(username, userid)
                self.destroy()
                database.reset_failure(userid)
                show_dashboard()
            else:
                if currentUser:
                    database.record_failure(userid)
                    currentUser = database.find_user(userid)
                    if currentUser[4] > time.time():
                        seconds_left = int(currentUser[4] - time.time())
                        self.message.configure(text=f"⚠️ Account is currently locked due to many failed attempts, you have {seconds_left} second(s) left until it has been unlocked.")
                        return
                    else:
                        tries = 5
                        tries = tries - currentUser[3]
                        self.message.configure(text=f"Login unsuccessful, you have {tries} tries left.")


    login_window = loginWindow()