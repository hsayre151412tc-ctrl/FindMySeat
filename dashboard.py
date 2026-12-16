import tkinter as tk
from tkinter import messagebox
from ui import COLORS, FONT, style_button
from reserve import open_reservation
from my_reservations import open_my_reservations
from available_seats import open_available_seats

def open_dashboard(parent, full_name, user_id):
    dashboard = tk.Toplevel(parent)
    dashboard.title("FindMySeat | Dashboard")
    dashboard.geometry("900x620")
    dashboard.resizable(False, False)
    dashboard.configure(bg=COLORS["background"])

    def logout():
        if messagebox.askyesno(
            "Log Out",
            "Are you sure you want to log out?",
            parent=dashboard
        ):
            dashboard.destroy()
            parent.deiconify()

    def show_my_reservations():
        open_my_reservations(dashboard, user_id)

    def show_available_seats():
        open_available_seats(dashboard)

    dashboard.protocol("WM_DELETE_WINDOW", logout)

    header = tk.Frame(dashboard, bg=COLORS["navy"], height=112)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="FindMySeat",
        font=(FONT, 23, "bold"),
        bg=COLORS["navy"],
        fg=COLORS["surface"]
    ).pack(anchor="w", padx=42, pady=(20, 0))

    tk.Label(
        header,
        text="CLASSROOM SEAT RESERVATION SYSTEM",
        font=(FONT, 9, "bold"),
        bg=COLORS["navy"],
        fg="#B9D4E8"
    ).pack(anchor="w", padx=44, pady=(2, 0))

    content = tk.Frame(dashboard, bg=COLORS["background"])
    content.pack(fill="both", expand=True, padx=48, pady=32)

    tk.Label(
        content,
        text=f"Welcome, {full_name}!",
        font=(FONT, 24, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w")

    tk.Label(
        content,
        text="What would you like to do today?",
        font=(FONT, 11),
        bg=COLORS["background"],
        fg=COLORS["muted"]
    ).pack(anchor="w", pady=(5, 24))

    options = tk.Frame(content, bg=COLORS["background"])
    options.pack(fill="x")

    features = [
        (
            "01",
            "Reserve a seat",
            "Choose a seat for your class.",
            lambda: open_reservation(dashboard, user_id)
        ),
        (
            "02",
            "My reservations",
            "Review your saved seat bookings.",
            show_my_reservations
        ),
        (
            "03",
            "Available seats",
            "See which classroom seats are open.",
            show_available_seats
        )
    ]

    for number, title, description, action in features:
        tile = tk.Frame(
            options,
            bg=COLORS["surface"],
            highlightthickness=1,
            highlightbackground=COLORS["border"],
            cursor="hand2"
        )
        tile.pack(fill="x", pady=7, ipady=5)

        number_label = tk.Label(
            tile,
            text=number,
            font=(FONT, 12, "bold"),
            bg=COLORS["soft_teal"],
            fg=COLORS["teal"],
            width=4,
            pady=10,
            cursor="hand2"
        )
        number_label.pack(side="left", padx=16, pady=12)

        text_area = tk.Frame(tile, bg=COLORS["surface"])
        text_area.pack(side="left", fill="x", expand=True, pady=12)

        title_label = tk.Label(
            text_area,
            text=title,
            font=(FONT, 12, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["navy"],
            cursor="hand2"
        )
        title_label.pack(anchor="w")

        description_label = tk.Label(
            text_area,
            text=description,
            font=(FONT, 9),
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            cursor="hand2"
        )
        description_label.pack(anchor="w", pady=(3, 0))

        for widget in (
            tile,
            number_label,
            text_area,
            title_label,
            description_label
        ):
            widget.bind(
                "<Button-1>",
                lambda event, callback=action: callback()
            )

    logout_button = tk.Button(
        content,
        text="LOG OUT",
        width=16,
        command=logout
    )
    style_button(logout_button, primary=False)
    logout_button.pack(anchor="e", pady=(20, 0))
