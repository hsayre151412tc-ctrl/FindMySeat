import tkinter as tk
from tkinter import messagebox
from ui import COLORS, FONT, style_button
from reserve import open_reservation
from database import get_user_id

def open_dashboard(parent, full_name, user_id):
    dashboard = tk.Toplevel(parent)
    dashboard.title("FindMySeat | Dashboard")
    dashboard.geometry("900x620")
    dashboard.resizable(False, False)
    dashboard.configure(bg=COLORS["background"])

    def logout():
        if messagebox.askyesno("Log Out", "Are you sure you want to log out?",
                               parent=dashboard):
            dashboard.destroy()
            parent.deiconify()

    dashboard.protocol("WM_DELETE_WINDOW", logout)

    header = tk.Frame(dashboard, bg=COLORS["navy"], height=112)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(header, text="FindMySeat", font=(FONT, 23, "bold"),
             bg=COLORS["navy"], fg=COLORS["surface"]).pack(anchor="w", padx=42, pady=(20, 0))
    tk.Label(header, text="CLASSROOM SEAT RESERVATION SYSTEM",
             font=(FONT, 9, "bold"), bg=COLORS["navy"],
             fg="#B9D4E8").pack(anchor="w", padx=44, pady=(2, 0))

    content = tk.Frame(dashboard, bg=COLORS["background"])
    content.pack(fill="both", expand=True, padx=48, pady=32)

    tk.Label(content, text=f"Welcome, {full_name}!",
             font=(FONT, 24, "bold"), bg=COLORS["background"],
             fg=COLORS["navy"]).pack(anchor="w")
    tk.Label(content, text="What would you like to do today?",
             font=(FONT, 11), bg=COLORS["background"],
             fg=COLORS["muted"]).pack(anchor="w", pady=(5, 24))

    options = tk.Frame(content, bg=COLORS["background"])
    options.pack(fill="x")

    features = [
        ("01", "Reserve a seat", "Choose a seat for your class."),
        ("02", "My reservations", "Review your saved seat bookings."),
        ("03", "Available seats", "See which classroom seats are open."),
    ]

    for number, title, description in features:
        tile = tk.Frame(options, bg=COLORS["surface"],
                        highlightthickness=1, highlightbackground=COLORS["border"])
        tile.pack(fill="x", pady=7, ipady=5)
        tk.Label(tile, text=number, font=(FONT, 12, "bold"),
                 bg=COLORS["soft_teal"], fg=COLORS["teal"],
                 width=4, pady=10).pack(side="left", padx=16, pady=12)
        text_area = tk.Frame(tile, bg=COLORS["surface"])
        text_area.pack(side="left", fill="x", expand=True, pady=12)
        tk.Label(text_area, text=title, font=(FONT, 12, "bold"),
                 bg=COLORS["surface"], fg=COLORS["navy"]).pack(anchor="w")
        tk.Label(text_area, text=description, font=(FONT, 9),
                 bg=COLORS["surface"], fg=COLORS["muted"]).pack(anchor="w", pady=(3, 0))

    tk.Label(content, text="More reservation features will be available here soon.",
             font=(FONT, 9), bg=COLORS["background"],
             fg=COLORS["muted"]).pack(anchor="w", pady=(15, 8))

    logout_button = tk.Button(content, text="LOG OUT", width=16, command=logout)
    style_button(logout_button, primary=False)
    logout_button.pack(anchor="e", pady=(3, 0))
