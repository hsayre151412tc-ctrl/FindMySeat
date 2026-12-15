import tkinter as tk
from tkinter import messagebox
from database import initialize_database, register_user
from ui import COLORS, FONT, style_button, style_entry


def open_register(parent):
    parent.withdraw()
    initialize_database()

    register_window = tk.Toplevel(parent)
    register_window.title("FindMySeat | Create Account")
    register_window.geometry("900x680")
    register_window.resizable(False, False)
    register_window.configure(bg=COLORS["background"])

    def go_back():
        register_window.destroy()
        parent.deiconify()

    register_window.protocol("WM_DELETE_WINDOW", go_back)
    tk.Frame(register_window, bg=COLORS["navy"], height=12).pack(fill="x")

    card = tk.Frame(register_window, bg=COLORS["surface"],
                    highlightthickness=1, highlightbackground=COLORS["border"])
    card.place(relx=0.5, rely=0.52, anchor="center", width=510, height=610)

    tk.Label(card, text="GET STARTED", font=(FONT, 11, "bold"),
             bg=COLORS["surface"], fg=COLORS["teal"]).pack(pady=(25, 7))
    tk.Label(card, text="Create your account", font=(FONT, 22, "bold"),
             bg=COLORS["surface"], fg=COLORS["navy"]).pack()
    tk.Label(card, text="Fill in the details below to join FindMySeat.",
             font=(FONT, 10), bg=COLORS["surface"],
             fg=COLORS["muted"]).pack(pady=(7, 17))

    form = tk.Frame(card, bg=COLORS["surface"])
    form.pack(fill="x", padx=65)

    def add_field(label_text, show=None):
        tk.Label(form, text=label_text.upper(), font=(FONT, 9, "bold"),
                 bg=COLORS["surface"], fg=COLORS["text"]).pack(anchor="w", pady=(9, 5))
        entry = tk.Entry(form, show=show) if show else tk.Entry(form)
        style_entry(entry)
        entry.pack(fill="x", ipady=7)
        return entry

    name_entry = add_field("Full Name")
    email_entry = add_field("Email Address")
    password_entry = add_field("Password", show="*")
    confirm_entry = add_field("Confirm Password", show="*")

    def register():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()

        if not name or not email or not password or not confirm:
            messagebox.showwarning("Missing Information", "Please complete all fields.",
                                   parent=register_window)
        elif "@" not in email:
            messagebox.showwarning("Invalid Email", "Please enter a valid email address.",
                                   parent=register_window)
        elif password != confirm:
            messagebox.showerror("Password Error", "Passwords do not match.",
                                 parent=register_window)
        else:
            success, message = register_user(name, email, password)
            if success:
                messagebox.showinfo("Registration Successful",
                                    message + "\nPlease log in.", parent=register_window)
                register_window.destroy()
                parent.deiconify()
            else:
                messagebox.showerror("Registration Failed", message,
                                     parent=register_window)

    register_button = tk.Button(card, text="CREATE ACCOUNT", width=28, command=register)
    style_button(register_button)
    register_button.pack(pady=(18, 7))

    back_button = tk.Button(card, text="← Back to login", command=go_back)
    back_button.configure(font=(FONT, 9), bg=COLORS["surface"],
                          fg=COLORS["muted"], activebackground=COLORS["surface"],
                          relief="flat", bd=0, cursor="hand2")
    back_button.pack()
    name_entry.focus_set()
    register_window.bind("<Return>", lambda event: register())
