import tkinter as tk
from login import open_login
from ui import COLORS, FONT, style_button


def main():
    root = tk.Tk()
    root.title("FindMySeat | Classroom Seat Reservation")
    root.geometry("900x620")
    root.resizable(False, False)
    root.configure(bg=COLORS["background"])

    # Top brand bar
    topbar = tk.Frame(root, bg=COLORS["navy"], height=12)
    topbar.pack(fill="x")
    topbar.pack_propagate(False)

    content = tk.Frame(root, bg=COLORS["background"])
    content.pack(expand=True, fill="both", padx=70, pady=45)

    card = tk.Frame(content, bg=COLORS["surface"], highlightthickness=1,
                    highlightbackground=COLORS["border"])
    card.pack(expand=True, fill="both")

    tk.Label(card, text="FINDMYSEAT", font=(FONT, 12, "bold"),
             bg=COLORS["surface"], fg=COLORS["teal"]).pack(pady=(65, 14))

    tk.Label(card, text="A better way to\nfind your seat.",
             font=(FONT, 30, "bold"), justify="center",
             bg=COLORS["surface"], fg=COLORS["navy"]).pack(pady=(0, 12))

    tk.Label(card, text="Classroom Seat Reservation System",
             font=(FONT, 12), bg=COLORS["surface"],
             fg=COLORS["muted"]).pack(pady=(0, 28))

    tk.Frame(card, bg=COLORS["teal"], height=3, width=70).pack(pady=(0, 28))

    tk.Label(card, text="Reserve your classroom seat with ease.",
             font=(FONT, 11), bg=COLORS["surface"],
             fg=COLORS["text"]).pack(pady=(0, 24))

    def get_started():
        open_login(root)

    start_button = tk.Button(card, text="GET STARTED", width=22,
                             command=get_started)
    style_button(start_button)
    start_button.pack()

    tk.Label(card, text="Simple  •  Organized  •  Convenient",
             font=(FONT, 9), bg=COLORS["surface"],
             fg=COLORS["muted"]).pack(side="bottom", pady=24)

    root.mainloop()


if __name__ == "__main__":
    main()
