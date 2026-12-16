
import tkinter as tk
from tkinter import ttk, messagebox

from ui import COLORS, FONT, style_button
from database import get_user_reservations, cancel_reservation


def open_my_reservations(parent, user_id):
    window = tk.Toplevel(parent)
    window.title("FindMySeat | My Reservations")
    window.geometry("900x620")
    window.resizable(False, False)
    window.configure(bg=COLORS["background"])

    tk.Label(
        window,
        text="My Reservations",
        font=(FONT, 24, "bold"),
        bg=COLORS["background"],
        fg=COLORS["navy"]
    ).pack(anchor="w", padx=40, pady=(30, 5))

    tk.Label(
        window,
        text="View and manage your classroom seat reservations.",
        font=(FONT, 10),
        bg=COLORS["background"],
        fg=COLORS["muted"]
    ).pack(anchor="w", padx=42, pady=(0, 25))

    table_frame = tk.Frame(
        window,
        bg=COLORS["surface"],
        highlightthickness=1,
        highlightbackground=COLORS["border"]
    )
    table_frame.pack(fill="both", expand=True, padx=40, pady=5)

    columns = ("reservation_id", "seat", "date", "status", "created")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )

    table.heading("reservation_id", text="ID")
    table.heading("seat", text="Seat Number")
    table.heading("date", text="Reservation Date")
    table.heading("status", text="Status")
    table.heading("created", text="Created At")

    table.column("reservation_id", width=60, anchor="center")
    table.column("seat", width=120, anchor="center")
    table.column("date", width=160, anchor="center")
    table.column("status", width=120, anchor="center")
    table.column("created", width=200, anchor="center")

    table.pack(fill="both", expand=True, padx=12, pady=12)

    def refresh_reservations():
        for item in table.get_children():
            table.delete(item)

        reservations = get_user_reservations(user_id)

        for reservation in reservations:
            table.insert("", "end", values=reservation)

        if not reservations:
            messagebox.showinfo(
                "My Reservations",
                "You don't have any reservations yet.",
                parent=window
            )

    def cancel_selected():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a reservation first.",
                parent=window
            )
            return

        values = table.item(selected[0], "values")
        reservation_id = values[0]
        status = values[3]

        if status != "Reserved":
            messagebox.showwarning(
                "Cannot Cancel",
                "This reservation is already cancelled.",
                parent=window
            )
            return

        confirm = messagebox.askyesno(
            "Cancel Reservation",
            "Are you sure you want to cancel this reservation?",
            parent=window
        )

        if confirm:
            success, message = cancel_reservation(
                reservation_id,
                user_id
            )

            if success:
                messagebox.showinfo(
                    "Success",
                    message,
                    parent=window
                )
                refresh_reservations()
            else:
                messagebox.showerror(
                    "Error",
                    message,
                    parent=window
                )

    buttons = tk.Frame(window, bg=COLORS["background"])
    buttons.pack(fill="x", padx=40, pady=20)

    refresh_button = tk.Button(
        buttons,
        text="REFRESH",
        width=16,
        command=refresh_reservations
    )
    style_button(refresh_button, primary=False)
    refresh_button.pack(side="left")

    cancel_button = tk.Button(
        buttons,
        text="CANCEL RESERVATION",
        width=22,
        command=cancel_selected
    )
    style_button(cancel_button, primary=True)
    cancel_button.pack(side="left", padx=10)

    close_button = tk.Button(
        buttons,
        text="CLOSE",
        width=16,
        command=window.destroy
    )
    style_button(close_button, primary=False)
    close_button.pack(side="right")

    refresh_reservations()
