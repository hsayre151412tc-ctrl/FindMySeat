
import tkinter as tk
from tkinter import messagebox
from register import open_register
from database import verify_login, get_user_name
from dashboard import open_dashboard


def open_login(root):
    root.withdraw()

    login_window = tk.Toplevel(root)
    login_window.title("FindMySeat - Login")
    login_window.geometry("900x600")
    login_window.configure(bg="#F3F5F9")

    def go_back():
        login_window.destroy()
        root.deiconify()

    title = tk.Label(
        login_window,
        text="Welcome Back!",
        font=("Arial", 28, "bold"),
        bg="#F3F5F9",
        fg="#1E3557"
    )
    title.pack(pady=(70, 10))

    subtitle = tk.Label(
        login_window,
        text="Login to your FindMySeat account",
        font=("Arial", 13),
        bg="#F3F5F9",
        fg="#555555"
    )
    subtitle.pack(pady=10)

    tk.Label(
        login_window,
        text="Email Address",
        font=("Arial", 12),
        bg="#F3F5F9"
    ).pack(pady=(25, 5))

    email_entry = tk.Entry(
        login_window,
        font=("Arial", 13),
        width=35
    )
    email_entry.pack(ipady=7)

    tk.Label(
        login_window,
        text="Password",
        font=("Arial", 12),
        bg="#F3F5F9"
    ).pack(pady=(20, 5))

    password_entry = tk.Entry(
        login_window,
        font=("Arial", 13),
        width=35,
        show="*"
    )
    password_entry.pack(ipady=7)

    def login():
        email = email_entry.get().strip()
        password = password_entry.get()
        
        if not email or not password:
            messagebox.showwarning(
                "Missing Information",
                "Please enter both email and password."
            )
        elif verify_login(email, password):
            full_name = get_user_name(email)
           
            messagebox.showinfo(
                "Login Successful",
                "Welcome to FindMySeat!"
            )
            login_window.destroy()
            open_dashboard(root, full_name)
            
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid email or password. Please try again."
            )
           
    tk.Button(
        login_window,
        text="LOGIN",
        font=("Times New Roman", 12, "bold"),
        bg="#1E3557",
        fg="white",
        width=25,
        height=2,
        command=login
    ).pack(pady=30)

    tk.Button(
        login_window,
        text="CREATE AN ACCOUNT",
        font=("Times New Roman", 11, "bold"),
        bg="#F3F5F9",
        fg="#1E3557",
        width=25,
        command=lambda: 
        open_register(login_window)
    ).pack(pady=10)

    tk.Button(
        login_window,
        text="BACK",
        font=("Arial", 10),
        command=go_back
    ).pack()

    login_window.protocol("WM_DELETE_WINDOW", go_back)
