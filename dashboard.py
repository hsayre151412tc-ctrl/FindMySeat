import tkinter as tk

def open_dashboard(parent, full_name):
    dashboard = tk.Toplevel(parent)
    dashboard.title("FindMySeat - Dashboard")
    dashboard.geometry("800x600")
    dashboard.resizable(False, False)
    
    dashboard.configure(bg="#28DEDE")
    
    header = tk.Frame(dashboard, bg="#28DEDE", height=100)
    header.pack(fill="x")
    
    tk.Label(
        header, 
        text=f"Welcome, {full_name}!",
        font=("Times New Roman", 24), 
        bg="#FFFFFF"
        ).pack(pady=30)
    tk.Label(
        header, 
        text="FindMySeat - Dashboard",
        font=("Times New Roman", 18), 
        bg="#FFFFFF"
        ).pack(pady=5)
    tk.Label(
        header, 
        text="Classroom Seat Reservation System",
        font=("Times New Roman", 11),
        fg="white",
        bg="#253B80",
        ).pack()
    tk.Label(
        dashboard,
        text=f"Welcome, {full_name}!",
        font=("Times New Roman", 22, "bold"),
        bg="#F4F6FA",
        fg="#253B80"
    ).pack(pady=(35, 10))
    tk.Label(
        dashboard,
        text="What would you like to do today?",
        font=("Times New Roman", 12),
        bg="#F4F6FA",
        fg="#555555"
    ).pack(pady=5)
    
    buttons = [
        "RESERVE A SEAT",
        "MY RESERVATIONS",
        "AVAILABLE SEATS",
        "LOG OUT",
    ]
    for button_text in buttons:
        tk.Button(
            dashboard,
            text=button_text,
            font=("Times New Roman", 12, "bold"),
            bg="#253B80",
            fg="white",
            
    activebackground="#3D5AAA9",
    
    activeforeground="white",
                width=25,
                height=2,
                cursor="hand2"
            ).pack(pady=10)
            
        