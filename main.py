import customtkinter as ctk
import database
import theme as t
from windows.login import show_login
from windows.register import show_register

database.create_database()

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.resizable(False, False)

app.title("Authentication App")
app.geometry("300x300")

app.configure(fg_color=t.BACKGROUND)

title = ctk.CTkLabel(
    app,
    text="Authentication System",
    font=(t.FONT, 23.5, "bold")
)

title.pack(padx=5, pady=30)

subtitle = ctk.CTkLabel(
    app,
    text="Login/signup system.",
    font=(t.FONT, 9.5)
)

subtitle.pack()

login_button = ctk.CTkButton(
    app,
    text="Log in",
    width=250,
    command=show_login,
    fg_color=t.ACCENT,
    hover_color=t.ACCENT_HOVER
)

login_button.pack(pady=15)

signup_button = ctk.CTkButton(
    app,
    text="Sign Up",
    width=250,
    command=show_register,
    fg_color=t.BUTTON,
    hover_color=t.HOVER_COLOUR
)

signup_button.pack(pady=15)


app.mainloop()