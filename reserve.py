
import tkinter as tk
from tkinter import messagebox
from ui import COLORS, FONT, style_button


def open_reservation(parent, user_id):
    window = tk.Toplevel(parent)
    window.title("FindMySeat | Reserve a Seat")
    window.geometry("900x620")
    window.resizable(False, False)
    window.configure(bg=COLORS["background"])

    # HEADER
    header = tk.Frame(window, bg=COLORS["navy"], height=100)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="Reserve a Seat",
        font=(FONT, 22, "bold"),
        bg=COLORS["navy"],
        fg=COLORS["surface"]
    ).pack(anchor="w", padx=40, pady=(22, 0))

    tk.Label(
        header,
        text="SELECT YOUR CLASSROOM SEAT",
        font=(FONT, 9, "bold"),
        bg=COLORS["navy"],
        fg="#B9D4E8"
    ).pack(anchor="w", padx=42)

    # CONTENT
    content = tk.Frame(window, bg=COLORS["background"])
    content.pack(fill="both", expand=True, padx=40, pady=25)

    tk.Label(
        content,
        text="Choose your preferred seat",
        font=(FONT, 16, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w")

    tk.Label(
        content,
        text="Select one seat from the classroom layout.",
        font=(FONT, 10),
        bg=COLORS["background"],
        fg=COLORS["muted"]
    ).pack(anchor="w", pady=(4, 15))

    selected_seat = tk.StringVar(value="No seat selected")

    seat_frame = tk.Frame(content, bg=COLORS["surface"])
    seat_frame.pack(fill="both", expand=True)

    tk.Label(
        seat_frame,
        text="CLASSROOM FRONT / TEACHER",
        font=(FONT, 9, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["muted"]
    ).pack(pady=12)

    grid = tk.Frame(seat_frame, bg=COLORS["surface"])
    grid.pack()

    def select_seat(seat_number):
        selected_seat.set(seat_number)

    for row in ["A", "B", "C", "D", "E"]:
        row_frame = tk.Frame(grid, bg=COLORS["surface"])
        row_frame.pack(pady=4)

        tk.Label(
            row_frame,
            text=row,
            font=(FONT, 10, "bold"),
            bg=COLORS["surface"],
            fg=COLORS["navy"],
            width=3
        ).pack(side="left")

        for col in range(1, 11):
            seat_number = f"{row}{col}"

            button = tk.Button(
                row_frame,
                text=str(col),
                width=4,
                command=lambda s=seat_number: select_seat(s)
            )
            button.pack(side="left", padx=3)

    tk.Label(
        content,
        text="Selected seat:",
        font=(FONT, 10, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w", pady=(15, 3))

    tk.Label(
        content,
        textvariable=selected_seat,
        font=(FONT, 12, "bold"),
        bg=COLORS["background"],
        fg=COLORS["teal"]
    ).pack(anchor="w")

    def confirm_selection():
        if selected_seat.get() == "No seat selected":
            messagebox.showwarning(
                "No Seat Selected",
                "Please select a seat first.",
                parent=window
            )
            return

        messagebox.showinfo(
            "Seat Selected",
            f"You selected seat {selected_seat.get()}.",
            parent=window
        )

    confirm_button = tk.Button(
        content,
        text="CONFIRM SEAT",
        width=18,
        command=confirm_selection
    )
    style_button(confirm_button, primary=True)
    confirm_button.pack(anchor="e", pady=10)
