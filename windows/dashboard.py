import customtkinter as ctk
import auth
import session
import theme as t
import widgets

def show_dashboard():
    isLoggedIn = session.check_session()
    if not isLoggedIn: # If a person manages to get into the dashboard without a user, 
        return False   # it will refuse to open without a non-existant SessionUser
    else:
        class dashboardWindow(ctk.CTkToplevel):
            def __init__(self, *args, fg_color = None, **kwargs):
                super().__init__(*args, fg_color=fg_color, **kwargs)

                def close_clear(): # Can be used for self.after/self.protocol
                    session.clear_session()
                    self.destroy()

                self.protocol("WM_DELETE_WINDOW", close_clear)
                self.focus()
                self.resizable(False, False)

                self.title("User Dashboard")
                self.geometry("520x360")
                self.configure(fg_color=t.BACKGROUND)

                self.sidebar = ctk.CTkFrame(self, fg_color=t.FRAME_COLOUR, corner_radius=0, width=185)
                self.sidebar.pack(side="left", fill="y")
                self.sidebar.pack_propagate(False)

                self.welcome_label = ctk.CTkLabel(self, text="Welcome, " + session.SessionUser["username"] + "!", font=(t.FONT, 22), wraplength=250)
                self.welcome_label.pack(pady=5)

                self.text = ctk.CTkLabel(self.sidebar, text="Account", font=(t.FONT, 17.5))
                self.text.pack(pady=10)

                self.changePass = ctk.CTkButton(self.sidebar, text="Change your password", command=lambda: self.changePassWindow(self), width=146, height=36, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                self.changePass.pack(pady=8, padx=12)

                self.changeUser = ctk.CTkButton(self.sidebar, text="Change your username", command=lambda: self.changeUserWindow(self), width=146, height=36, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                self.changeUser.pack(pady=8, padx=12)

                self.gap = ctk.CTkLabel(self.sidebar, text="")
                self.gap.pack(pady=20)

                self.Logout = ctk.CTkButton(self.sidebar, text="Logout", command=self.logout, width=146, height=36, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                self.Logout.pack(pady=8, padx=12)

                self.deleteAccount = ctk.CTkButton(self.sidebar, text="Delete Account", command=lambda: self.deleteAccountWindow(self), width=146, height=36, fg_color=t.DANGER, hover_color=t.DANGER_HOVER)
                self.deleteAccount.pack(pady=8, padx=12)

                self.infobar = ctk.CTkFrame(self, fg_color=t.BACKGROUND_LIGHTER, corner_radius=14, width=250, height=105)
                self.infobar.pack(pady=15)
                self.infobar.grid_propagate(False)

                self.infobar.columnconfigure(1, weight=1)

                ctk.CTkLabel(self.infobar, text="Username").grid(row=0, column=0, sticky="w", padx=16, pady=(12, 4))
                ctk.CTkLabel(self.infobar, text=session.SessionUser["username"]).grid(row=0, column=1, sticky="e", padx=16, pady=(12, 4))

                ctk.CTkLabel(self.infobar, text="UserID").grid(row=1, column=0, sticky="w", padx=16, pady=(12, 4))
                self.userid_value = ctk.CTkButton(self.infobar, text="Reveal", anchor="e", command=self.reveal_userid, fg_color=t.BACKGROUND_LIGHTER, hover_color=t.BACKGROUND_LIGHTER)
                self.userid_value.grid(row=1, column=1, sticky="e", padx=16, pady=(12, 4))

            def logout(self):
                self.destroy()
                session.clear_session()

            def reveal_userid(self):
                self.userid_value.configure(text=session.SessionUser["userid"])
                self.after(5000, lambda: self.userid_value.configure(text="Reveal"))

            class changePassWindow(ctk.CTkToplevel):
                def __init__(self, *args, fg_color = None, **kwargs):
                    super().__init__(*args, fg_color=fg_color, **kwargs)
                    self.geometry("350x240")
                    self.title("Change Password")
                    self.resizable(False, False)

                    self.focus()

                    self.newPass = widgets.make_field(self, "New Password", icon="lock.png")

                    self.confirmPass = widgets.make_field(self, "Confirm New Password", show="*", icon="lock.png")

                    self.password = widgets.make_field(self, "Current Password", show="*", icon="lock.png")

                    self.changePassButton = ctk.CTkButton(self, text="Change Password", command=self.change_password, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                    self.changePassButton.pack(pady=8)

                    self.message = ctk.CTkLabel(self, text="", wraplength=300)
                    self.message.pack(pady=8)

                def close_clear(self):
                    session.clear_session()
                    self.master.destroy()
                
                def change_password(self):
                    newPassword = self.newPass.get()
                    confirmedPass = self.confirmPass.get()
                    password = self.password.get()
                    userid = session.SessionUser["userid"]
                    self.message.configure(text="")
                    
                    if not confirmedPass.strip() or not newPassword.strip():
                        self.message.configure(text="Fields cannot be empty!")
                        return
                    elif confirmedPass != newPassword:
                        self.message.configure(text="Passwords do not match!")
                        return

                    ok, message = auth.change_password(newPassword, userid, password)
                    self.message.configure(text=message)

                    if ok:
                        self.after(1250, self.close_clear)

            class changeUserWindow(ctk.CTkToplevel):
                def __init__(self, *args, fg_color = None, **kwargs):
                    super().__init__(*args, fg_color=fg_color, **kwargs)
                    self.geometry("350x200")
                    self.title("Change Username")
                    self.resizable(False, False)

                    self.focus()

                    self.newUser = widgets.make_field(self, "New Username", icon="user.png")

                    self.password = widgets.make_field(self, "Password", show="*", icon="lock.png")

                    self.changeUserButton = ctk.CTkButton(self, text="Change Username", command=self.change_username, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                    self.changeUserButton.pack(pady=8)

                    self.message = ctk.CTkLabel(self, text="", wraplength=300)
                    self.message.pack(pady=8)

                def close_clear(self):
                    session.clear_session()
                    self.master.destroy()

                def change_username(self):
                    newUsername = self.newUser.get()
                    password = self.password.get()
                    userid = session.SessionUser["userid"]
                    self.message.configure(text="")

                    ok, message = auth.change_username(newUsername, userid, password)
                    self.message.configure(text=message)

                    if ok:
                        self.after(1250, self.close_clear)

            class deleteAccountWindow(ctk.CTkToplevel):
                def __init__(self, *args, fg_color = None, **kwargs):
                    super().__init__(*args, fg_color=fg_color, **kwargs)
                    self.focus()
                    self.resizable(False, False)

                    self.geometry("300x300")
                    self.title("Delete your account")
                    self.configure(fg_color=t.BACKGROUND)

                    self.password = widgets.make_field(self, "Password", show="*", icon="lock.png")

                    self.message = ctk.CTkLabel(self, text="")
                    self.message.pack(pady=8)

                    self.deleteAccountButton = ctk.CTkButton(self, text="Delete your account", command=self.check_password, fg_color=t.DANGER, hover_color=t.DANGER_HOVER)
                    self.deleteAccountButton.pack(pady=8)

                    self.cancel = ctk.CTkButton(self, text="Cancel", command=self.destroy, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                    self.cancel.pack(pady=8)
                def check_password(self):
                    password = self.password.get()
                    self.message.configure(text="")

                    userid = session.SessionUser["userid"]

                    if not auth.verify_password(userid, password):
                        self.message.configure(text="Incorrect Password!")
                        return
                    else:
                        self.master.confirmationWindow(self.master)

            class confirmationWindow(ctk.CTkToplevel):
                def __init__(self, *args, fg_color = None, **kwargs,):
                    super().__init__(*args, fg_color=fg_color, **kwargs)
                    self.geometry("350x200")
                    self.resizable(False, False)

                    self.focus()

                    self.message = ctk.CTkLabel(self, text="Are you sure you would like to delete your account? This is irreversible.", wraplength=250)
                    self.message.pack(pady=8)

                    self.confirm = ctk.CTkButton(self, text="Yes", command=self.delete_user, fg_color=t.DANGER, hover_color=t.DANGER_HOVER)
                    self.confirm.pack(pady=10)

                    self.cancel = ctk.CTkButton(self, text="Cancel", command=self.destroy, fg_color=t.BUTTON_LIGHTER, hover_color=t.HOVERCOLOUR_LIGHTER)
                    self.cancel.pack(pady=10)

                def delete_user(self):
                    userid = session.SessionUser["userid"]
                    self.message.configure(text="")

                    ok, message = auth.delete_user(userid)

                    if ok:
                        session.clear_session()
                        self.master.destroy()
                    else:
                        self.message.configure(text=message)

        dashboard_window = dashboardWindow()
