import customtkinter as ctk
import auth
import theme as t
import widgets

def show_register():
    class signupWindow(ctk.CTkToplevel):
        def __init__(self, *args, fg_color = None, **kwargs):
            super().__init__(*args, fg_color=fg_color, **kwargs)
            self.focus()
            self.resizable(False, False)

            self.title("Account Register")
            self.geometry("350x350")

            self.configure(fg_color=t.BACKGROUND)

            self.heading = ctk.CTkLabel(self, text="Account Register", font=(t.FONT, 23.5, "bold"))
            self.heading.pack(pady=5)

            self.username = widgets.make_field(self, "Username", icon="user.png")

            self.password = widgets.make_field(self, "Password", show="*", icon="lock.png")

            self.confirm_password = widgets.make_field(self, "Confirm Password", show="*", icon="lock.png")

            self.message = ctk.CTkLabel(self, text="", wraplength=300)
            self.message.pack(pady=1)

            self.message1 = ctk.CTkLabel(self, text="", wraplength=300)
            self.message1.pack(pady=1)

            registerButton = ctk.CTkButton(
                self,
                text="Register Account",
                command=self.create_account,
                fg_color=t.ACCENT,
                hover_color=t.ACCENT_HOVER
            )
            registerButton.pack(pady=20)

        def create_account(self):
            username = self.username.get()
            password = self.password.get()
            confirm_password = self.confirm_password.get()
            self.message.configure(text="")
            self.message1.configure(text="")

            if password != confirm_password:
                self.message.configure(text="Passwords do not match")
                return

            ok, result = auth.create_account(username, password)

            if ok:
                self.message.configure(text="Account Created!")
                self.message1.configure(text=f"Your UserID is: {result}, It is now saved into your clipboard.")
                self.clipboard_clear()
                self.clipboard_append(result)
                self.update()
            else:
                self.message.configure(text=result)
    signup_Window = signupWindow()
