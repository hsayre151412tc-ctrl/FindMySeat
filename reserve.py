
import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime

from ui import COLORS, FONT, style_button
from database import (
    get_available_seats,
    get_all_seats,
    reserve_seat

)


def open_reservation(parent, user_id):
    window = tk.Toplevel(parent)
    window.title("FindMySeat | Reserve a Seat")
    window.geometry("900x620")
    window.resizable(False, False)
    window.configure(bg=COLORS["background"])

    selected_seat = {
        "id": None,
        "number": None
    }

    seat_buttons = {}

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
        text="CLASSROOM SEAT RESERVATION",
        font=(FONT, 9, "bold"),
        bg=COLORS["navy"],
        fg="#B9D4E8"
    ).pack(anchor="w", padx=42)

    content = tk.Frame(window, bg=COLORS["background"])
    content.pack(fill="both", expand=True, padx=35, pady=20)

    tk.Label(
        content,
        text="Choose your preferred seat",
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

    reservation_date = tk.StringVar(
        value=date.today().isoformat()
    )

    date_entry = tk.Entry(
        date_frame,
        textvariable=reservation_date,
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

    load_seat_buttons()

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

    tk.Label(
        legend,
        text="■ Selected",
        font=(FONT, 9),
        fg=COLORS["navy"],
        bg=COLORS["surface"]
    ).pack(side="left", padx=10)

    selected_label = tk.StringVar(
        value="No seat selected"
    )

    tk.Label(
        content,
        text="Selected seat:",
        font=(FONT, 10, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w", pady=(10, 2))

    tk.Label(
        content,
        textvariable=selected_label,
        font=(FONT, 12, "bold"),
        bg=COLORS["background"],
        fg=COLORS["teal"]
    ).pack(anchor="w")

    def select_seat(seat_id, seat_number):
        selected_seat["id"] = seat_id
        selected_seat["number"] = seat_number

        selected_label.set(seat_number)
        refresh_seats()

    def refresh_seats():
        selected_date = reservation_date.get().strip()

        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Invalid Date",
                "Please enter the date using YYYY-MM-DD.",
                parent=window
            )
            return False

        if selected_date < date.today().isoformat():
            messagebox.showwarning(
                "Invalid Date",
                "Past dates cannot be reserved.",
                parent=window
            )
            return False

        try:
            available_seats = get_available_seats(selected_date)

            available_ids = {
                seat[0] for seat in available_seats
            }

            # Clear selection only if the seat is no longer available
            if selected_seat["id"] not in available_ids:
                selected_seat["id"] = None
                selected_seat["number"] = None
                selected_label.set("No seat selected")

            for seat_id, button in seat_buttons.items():

                if seat_id == selected_seat["id"]:
                    button.configure(
                        state="normal",
                        bg=COLORS["navy"],
                        fg="white",
                        activebackground=COLORS["navy"]
                    )

                elif seat_id in available_ids:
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

            return True

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Unable to load seats:\n{error}",
                parent=window
            )
            return False

        # CREATE SEAT BUTTONS
    def load_seat_buttons():
        try:
            all_seats = get_all_seats()

            for row in ["A", "B", "C", "D", "E"]:
                row_frame = tk.Frame(
                    grid,
                    bg=COLORS["surface"]
                )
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
                        (
                            item for item in all_seats
                            if item[1] == seat_number
                        ),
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
                        cursor="hand2",
                        command=lambda sid=seat_id, sn=seat_number:
                            select_seat(sid, sn)
                    )

                    button.pack(side="left", padx=3)
                    seat_buttons[seat_id] = button

            refresh_seats()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Unable to load classroom seats:\n{error}",
                parent=window
            )
    # CHECK AVAILABILITY
    check_button = tk.Button(
        date_frame,
        text="CHECK",
        command=refresh_seats
    )
    style_button(check_button, primary=False)
    check_button.pack(side="left", padx=5)

            # CONFIRM RESERVATION
    def confirm_reservation():
        seat_id = selected_seat["id"]
        seat_number = selected_seat["number"]
        selected_date = reservation_date.get().strip()

        if seat_id is None:
            messagebox.showwarning(
                "No Seat Selected",
                "Please select an available seat.",
                parent=window
            )
            return

        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Invalid Date",
                "Please enter the date using YYYY-MM-DD.",
                parent=window
            )
            return

        if selected_date < date.today().isoformat():
            messagebox.showwarning(
                "Invalid Date",
                "Past dates cannot be reserved.",
                parent=window
            )
            return

        try:
            available_seats = get_available_seats(selected_date)

            if not any(seat[0] == seat_id for seat in available_seats):
                messagebox.showwarning(
                    "Seat Unavailable",
                    "This seat has already been reserved.",
                    parent=window
                )
                refresh_seats()
                return

            success, message = reserve_seat(
                user_id,
                seat_id,
                selected_date
            )

            if success:
                messagebox.showinfo(
                    "Reservation Successful",
                    f"Seat {seat_number} reserved successfully!",
                    parent=window
                )

                selected_seat["id"] = None
                selected_seat["number"] = None
                selected_label.set("No seat selected")

                refresh_seats()

            else:
                messagebox.showerror(
                    "Reservation Failed",
                    message,
                    parent=window
                )
                refresh_seats()

        except Exception as error:
            messagebox.showerror(
                "Reservation Error",
                str(error),
                parent=window
            )

    confirm_button = tk.Button(
        content,
        text="CONFIRM RESERVATION",
        width=25,
        command=confirm_reservation
    )

    style_button(confirm_button, primary=True)
    confirm_button.pack(anchor="e", pady=(10, 0))

    load_seat_buttons()