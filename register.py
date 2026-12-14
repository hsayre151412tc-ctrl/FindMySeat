
import tkinter as tk
from tkinter import messagebox
from database import initialize_database, register_user



def open_register(parent):
    parent.withdraw()
    initialize_database()

    register_window = tk.Toplevel(parent)
    register_window.title("FindMySeat - Registration")
    register_window.geometry("900x600")
    register_window.configure(bg="#F3F5F9")

    def go_back():
        register_window.destroy()
        parent.deiconify()

    title = tk.Label(
        register_window,
        text="FindMySeat",
        font=("Times New Roman", 28, "bold"),
        bg="#F3F5F9",
        fg="#1E3557"
    )
    title.pack(pady=(40, 5))

    subtitle = tk.Label(
        register_window,
        text="Register to start reserving your classroom seat",
        font=("Times New Roman", 14),
        bg="#F3F5F9",
        fg="#555555"
    )
    subtitle.pack(pady=5)

    tk.Label(
        register_window,
        text="Full Name",
        bg="#F3F5F9",
        font=("Times New Roman", 12)
    ).pack(pady=(20, 5))

    name_entry = tk.Entry(
        register_window,
        font=("Times New Roman", 12),
        width=35
    )
    name_entry.pack(ipady=5)

    tk.Label(
        register_window,
        text="Email Address",
        bg="#F3F5F9",
        font=("Times New Roman", 12)
    ).pack(pady=(12, 5))

    email_entry = tk.Entry(
        register_window,
        font=("Times New Roman", 12),
        width=35
    )
    email_entry.pack(ipady=5)

    tk.Label(
        register_window,
        text="Password",
        bg="#F3F5F9",
        font=("Times New Roman", 12)
    ).pack(pady=(12, 5))

    password_entry = tk.Entry(
        register_window,
        font=("Times New Roman", 12),
        width=35,
        show="*"
    )
    password_entry.pack(ipady=5)

    tk.Label(
        register_window,
        text="Confirm Password",
        bg="#F3F5F9",
        font=("Times New Roman", 12)
    ).pack(pady=(12, 5))

    confirm_entry = tk.Entry(
        register_window,
        font=("Times New Roman", 12),
        width=35,
        show="*"
    )
    confirm_entry.pack(ipady=5)
    def register():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()
        

        if not name or not email or not password or not confirm:
            messagebox.showwarning(
                "Missing Information",
                "Please complete all fields."
            )

        elif "@" not in email:
            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )

        elif password != confirm:
            messagebox.showerror(
                "Password Error",
                "Passwords do not match."
            )

        else:
            success, message = register_user(
                name, email, password
            )

            if success:
                messagebox.showinfo(
                    "Registration Successful",
                    message + "\nPlease log in."
                )
                register_window.destroy()
                parent.deiconify()
            else:
                messagebox.showerror(
                    "Registration Failed",
                    message
                )
    tk.Button(
        register_window,
        text="REGISTER",
        font=("Times New Roman", 12, "bold"),
        fg="white",
        bg="#1E3557",
        width=25,
        height=2,
        command=register
    ).pack(pady=20)

    tk.Button(
        register_window,
        text="BACK TO LOGIN",
        font=("Times New Roman", 10),
        command=go_back
    ).pack()

    register_window.protocol("WM_DELETE_WINDOW", go_back)
