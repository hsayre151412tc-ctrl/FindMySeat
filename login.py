import tkinter as tk
from tkinter import messagebox
from register import open_register
from database import verify_login, get_user_name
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

    tk.Frame(login_window, bg=COLORS["navy"], height=12).pack(fill="x")

    card = tk.Frame(login_window, bg=COLORS["surface"],
                    highlightthickness=1, highlightbackground=COLORS["border"])
    card.place(relx=0.5, rely=0.52, anchor="center", width=480, height=520)

    tk.Label(card, text="WELCOME BACK", font=(FONT, 11, "bold"),
             bg=COLORS["surface"], fg=COLORS["teal"]).pack(pady=(35, 8))
    tk.Label(card, text="Log in to your account", font=(FONT, 23, "bold"),
             bg=COLORS["surface"], fg=COLORS["navy"]).pack()
    tk.Label(card, text="Enter your details to continue to FindMySeat.",
             font=(FONT, 10), bg=COLORS["surface"],
             fg=COLORS["muted"]).pack(pady=(8, 25))

    form = tk.Frame(card, bg=COLORS["surface"])
    form.pack(fill="x", padx=55)

    tk.Label(form, text="EMAIL ADDRESS", font=(FONT, 9, "bold"),
             bg=COLORS["surface"], fg=COLORS["text"]).pack(anchor="w", pady=(0, 7))
    email_entry = tk.Entry(form)
    style_entry(email_entry)
    email_entry.pack(fill="x", ipady=9)

    tk.Label(form, text="PASSWORD", font=(FONT, 9, "bold"),
             bg=COLORS["surface"], fg=COLORS["text"]).pack(anchor="w", pady=(18, 7))
    password_entry = tk.Entry(form, show="*")
    style_entry(password_entry)
    password_entry.pack(fill="x", ipady=9)

    def login():
        email = email_entry.get().strip()
        password = password_entry.get()

        if not email or not password:
            messagebox.showwarning("Missing Information",
                                   "Please enter both email and password.",
                                   parent=login_window)
            return

        if verify_login(email, password):
            full_name = get_user_name(email)
            messagebox.showinfo("Login Successful", "Welcome to FindMySeat!",
                                parent=login_window)
            login_window.destroy()
            open_dashboard(root, full_name or "Student")
        else:
            messagebox.showerror("Login Failed",
                                 "Invalid email or password. Please try again.",
                                 parent=login_window)

    login_button = tk.Button(card, text="LOG IN", width=28, command=login)
    style_button(login_button)
    login_button.pack(pady=(25, 12))

    register_button = tk.Button(
        card, text="CREATE AN ACCOUNT", width=28,
        command=lambda: open_register(login_window)
    )
    style_button(register_button, primary=False)
    register_button.pack(pady=3)

    back_button = tk.Button(card, text="← Back to welcome screen",
                            command=go_back)
    back_button.configure(font=(FONT, 9), bg=COLORS["surface"],
                          fg=COLORS["muted"], activebackground=COLORS["surface"],
                          relief="flat", bd=0, cursor="hand2")
    back_button.pack(pady=(15, 0))

    email_entry.focus_set()
    login_window.bind("<Return>", lambda event: login())
