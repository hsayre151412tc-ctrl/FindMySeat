"""Shared colors and small styling helpers for FindMySeat."""

COLORS = {
    "navy": "#183153",
    "navy_dark": "#10243D",
    "teal": "#16A6A1",
    "teal_hover": "#118984",
    "background": "#F3F6FA",
    "surface": "#FFFFFF",
    "text": "#243447",
    "muted": "#718096",
    "border": "#DCE4ED",
    "soft_teal": "#E8F7F6",
    "danger": "#B54747",
}

FONT = "Segoe UI"


def style_button(button, primary=True):
    """Apply a consistent, clean style to a Tkinter button."""
    if primary:
        button.configure(
            bg=COLORS["teal"],
            fg=COLORS["surface"],
            activebackground=COLORS["teal_hover"],
            activeforeground=COLORS["surface"],
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(FONT, 10, "bold"),
            padx=18,
            pady=11,
        )
    else:
        button.configure(
            bg=COLORS["surface"],
            fg=COLORS["navy"],
            activebackground=COLORS["soft_teal"],
            activeforeground=COLORS["navy"],
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(FONT, 10, "bold"),
            padx=16,
            pady=10,
        )
    return button


def style_entry(entry):
    entry.configure(
        font=(FONT, 11),
        relief="flat",
        bd=0,
        bg=COLORS["surface"],
        fg=COLORS["text"],
        insertbackground=COLORS["navy"],
        highlightthickness=1,
        highlightbackground=COLORS["border"],
        highlightcolor=COLORS["teal"],
    )
    return entry
