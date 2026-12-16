
import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime

from ui import COLORS, FONT, style_button
from database import get_available_seats, get_all_seats


def open_available_seats(parent):
    window = tk.Toplevel(parent)
    window.title("FindMySeat | Available Seats")
    window.geometry("900x620")
    window.resizable(False, False)
    window.configure(bg=COLORS["background"])

    header = tk.Frame(window, bg=COLORS["navy"], height=100)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="Available Seats",
        font=(FONT, 22, "bold"),
        bg=COLORS["navy"],
        fg=COLORS["surface"]
    ).pack(anchor="w", padx=40, pady=(22, 0))

    tk.Label(
        header,
        text="CLASSROOM SEAT AVAILABILITY",
        font=(FONT, 9, "bold"),
        bg=COLORS["navy"],
        fg="#B9D4E8"
    ).pack(anchor="w", padx=42)

    content = tk.Frame(window, bg=COLORS["background"])
    content.pack(fill="both", expand=True, padx=35, pady=20)

    tk.Label(
        content,
        text="Check classroom seat availability",
        font=(FONT, 16, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w")

    date_frame = tk.Frame(content, bg=COLORS["background"])
    date_frame.pack(fill="x", pady=12)

    tk.Label(
        date_frame,
        text="Reservation date:",
        font=(FONT, 10, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(side="left")

    selected_date = tk.StringVar(value=date.today().isoformat())

    date_entry = tk.Entry(
        date_frame,
        textvariable=selected_date,
        font=(FONT, 10),
        width=15
    )
    date_entry.pack(side="left", padx=10)

    tk.Label(
        date_frame,
        text="Format: YYYY-MM-DD",
        font=(FONT, 9),
        bg=COLORS["background"],
        fg=COLORS["muted"]
    ).pack(side="left")

    seat_frame = tk.Frame(
        content,
        bg=COLORS["surface"],
        highlightthickness=1,
        highlightbackground=COLORS["border"]
    )
    seat_frame.pack(fill="both", expand=True)

    tk.Label(
        seat_frame,
        text="CLASSROOM FRONT / TEACHER",
        font=(FONT, 9, "bold"),
        bg=COLORS["surface"],
        fg=COLORS["muted"]
    ).pack(pady=10)

    grid = tk.Frame(seat_frame, bg=COLORS["surface"])
    grid.pack()

    legend = tk.Frame(seat_frame, bg=COLORS["surface"])
    legend.pack(pady=10)

    tk.Label(
        legend,
        text="■ Available",
        font=(FONT, 9),
        fg=COLORS["teal"],
        bg=COLORS["surface"]
    ).pack(side="left", padx=10)

    tk.Label(
        legend,
        text="■ Reserved",
        font=(FONT, 9),
        fg="#C45B5B",
        bg=COLORS["surface"]
    ).pack(side="left", padx=10)

    seat_buttons = {}

    def refresh_seats():
        try:
            parsed_date = datetime.strptime(
                selected_date.get().strip(),
                "%Y-%m-%d"
            ).date()

            if parsed_date < date.today():
                messagebox.showwarning(
                    "Invalid Date",
                    "Past dates cannot be checked.",
                    parent=window
                )
                return

            available_seats = get_available_seats(
                parsed_date.isoformat()
            )

            available_ids = {seat[0] for seat in available_seats}

            for seat_id, button in seat_buttons.items():
                if seat_id in available_ids:
                    button.configure(
                        state="normal",
                        bg=COLORS["soft_teal"],
                        fg=COLORS["teal"],
                        activebackground=COLORS["teal"]
                    )
                else:
                    button.configure(
                        state="disabled",
                        bg="#F3DADA",
                        fg="#C45B5B",
                        disabledforeground="#C45B5B"
                    )

            available_count = len(available_seats)
            reserved_count = len(seat_buttons) - available_count

            summary_label.configure(
                text=f"Available: {available_count}    Reserved: {reserved_count}    Total: {len(seat_buttons)}"
            )

        except ValueError:
            messagebox.showwarning(
                "Invalid Date",
                "Please enter the date using YYYY-MM-DD.",
                parent=window
            )

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                str(error),
                parent=window
            )

    all_seats = get_all_seats()

    for row in ["A", "B", "C", "D", "E"]:
        row_frame = tk.Frame(grid, bg=COLORS["surface"])
        row_frame.pack(pady=3)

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

            seat = next(
                (item for item in all_seats if item[1] == seat_number),
                None
            )

            if seat is None:
                continue

            seat_id = seat[0]

            button = tk.Button(
                row_frame,
                text=str(col),
                width=4,
                font=(FONT, 9, "bold"),
                relief="flat",
                state="disabled"
            )
            button.pack(side="left", padx=3)

            seat_buttons[seat_id] = button

    summary_label = tk.Label(
        content,
        text="Available: 0    Reserved: 0    Total: 50",
        font=(FONT, 11, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    )
    summary_label.pack(anchor="w", pady=(12, 5))

    buttons = tk.Frame(content, bg=COLORS["background"])
    buttons.pack(fill="x", pady=8)

    check_button = tk.Button(
        buttons,
        text="CHECK AVAILABILITY",
        width=22,
        command=refresh_seats
    )
    style_button(check_button, primary=True)
    check_button.pack(side="left")

    close_button = tk.Button(
        buttons,
        text="CLOSE",
        width=15,
        command=window.destroy
    )
    style_button(close_button, primary=False)
    close_button.pack(side="right")

    refresh_seats()
