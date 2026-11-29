import os
import customtkinter as ctk
from PIL import Image
import theme as t

ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")


def load_icon(name, size=(20, 20), color=None):
    og = Image.open(os.path.join(ICON_DIR, name)).convert("RGBA")

    tinted = Image.new("RGBA", og.size, color)
    tinted.putalpha(og.getchannel("A"))

    return ctk.CTkImage(light_image=tinted, dark_image=tinted, size=size)


def make_field(parent, placeholder, show=None, icon=None):
    holder = ctk.CTkFrame(parent, fg_color="transparent")
    holder.pack(pady=5)

    row = ctk.CTkFrame(holder, fg_color="transparent")
    row.pack()

    if icon:
        ctk.CTkLabel(row, text="", image=load_icon(icon), width=30).pack(side="left")

    entry = ctk.CTkEntry(
        row,
        placeholder_text=placeholder,
        width=230,
        height=36,
        border_width=0,
        corner_radius=0,
        fg_color="transparent",
    )
    if show:
        entry.configure(show=show)
    entry.pack(side="left")

    line = ctk.CTkFrame(holder, width=260, height=3, fg_color=t.LINE, corner_radius=0)
    line.pack()

    entry.bind("<FocusIn>", lambda event: line.configure(fg_color=t.ACCENT))
    entry.bind("<FocusOut>", lambda event: line.configure(fg_color=t.LINE))

    return entry