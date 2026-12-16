import tkinter as tk
from tkinter import messagebox

from register import open_register
from database import (
    verify_login,
    get_user_name,
    get_user_id
)
from dashboard import open_dashboard
from ui import COLORS, FONT, style_button, style_entry


def open_login(root):
    root.withdraw()

    login_window = tk.Toplevel(root)
    login_window.title("FindMySeat | Login")
    login_window.geometry("900x620")
    login_window.resizable(False, False)
    login_window.configure(bg=COLORS["background"])

    def go_back():
        login_window.destroy()
        root.deiconify()

    login_window.protocol("WM_DELETE_WINDOW", go_back)

    tk.Frame(
        login_window,
        bg=COLORS["navy"],
        height=12
    ).pack(fill="x")

    card = tk.Frame(
        login_window,
        bg=COLORS["surface"],
        highlightthickness=1,
        highlightbackground=COLORS["border"]
    )
    card.place(
        relx=0.5,
        rely=0.52,
        anchor="center",
        width=480,
        height=520
    )

    tk.Label(
        card,
        text="WELCOME BACK",
        font=(FONT, 11, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["teal"]
    ).pack(pady=(38, 8))

    tk.Label(
        card,
        text="Log in to your account",
        font=(FONT, 23, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["navy"]
    ).pack()

    tk.Label(
        card,
        text="Enter your details to continue to FindMySeat.",
        font=(FONT, 10),
        bg=COLORS["surface"],
        fg=COLORS["muted"]
    ).pack(pady=(8, 25))

    tk.Label(
        card,
        text="EMAIL ADDRESS",
        font=(FONT, 9, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["navy"]
    ).pack(anchor="w", padx=55)

    email_entry = tk.Entry(
        card,
        font=(FONT, 11),
        width=39,
        relief="solid",
        bd=1
    )
    style_entry(email_entry)
    email_entry.pack(pady=(7, 18), ipady=8)

    tk.Label(
        card,
        text="PASSWORD",
        font=(FONT, 9, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["navy"]
    ).pack(anchor="w", padx=55)

    password_entry = tk.Entry(
        card,
        font=(FONT, 11),
        width=39,
        show="*",
        relief="solid",
        bd=1
    )
    style_entry(password_entry)
    password_entry.pack(pady=(7, 5), ipady=8)

    def login():
        email = email_entry.get().strip()
        password = password_entry.get()

        if not email or not password:
            messagebox.showwarning(
                "Missing Information",
                "Please enter your email and password.",
                parent=login_window
            )
            return

        try:
            if verify_login(email, password):

                full_name = get_user_name(email)
                user_id = get_user_id(email)

                if user_id is None:
                    messagebox.showerror(
                        "Login Error",
                        "Unable to retrieve your account information.",
                        parent=login_window
                    )
                    return

                messagebox.showinfo(
                    "Login Successful",
                    "Welcome to FindMySeat!",
                    parent=login_window
                )

                login_window.destroy()

                open_dashboard(
                    root,
                    full_name or "Student",
                    user_id
                )

            else:
                messagebox.showerror(
                    "Login Failed",
                    "Invalid email or password.",
                    parent=login_window
                )

        except Exception as error:
            messagebox.showerror(
                "Login Error",
                str(error),
                parent=login_window
            )

    login_button = tk.Button(
        card,
        text="LOG IN",
        font=(FONT, 11, "bold"),
        width=32,
        height=2,
        relief="flat",
        cursor="hand2",
        command=login
    )
    style_button(login_button, primary=True)
    login_button.pack(pady=(22, 12))

    register_frame = tk.Frame(
        card,
        bg=COLORS["surface"]
    )
    register_frame.pack(pady=5)

    tk.Label(
        register_frame,
        text="Don't have an account?",
        font=(FONT, 9),
        bg=COLORS["surface"],
        fg=COLORS["muted"]
    ).pack(side="left", padx=3)

    register_button = tk.Button(
        register_frame,
        text="Register",
        font=(FONT, 9, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        bg=COLORS["surface"],
        fg=COLORS["teal"],
        activebackground=COLORS["surface"],
        activeforeground=COLORS["navy"],
        command=lambda: open_register(login_window)
    )
    register_button.pack(side="left")

    back_button = tk.Button(
        card,
        text="BACK",
        font=(FONT, 9),
        relief="flat",
        bd=0,
        cursor="hand2",
        bg=COLORS["surface"],
        fg=COLORS["muted"],
        command=go_back
    )
    back_button.pack(pady=(8, 0))

    email_entry.focus_set()
    login_window.bind("<Return>", lambda event: login())
