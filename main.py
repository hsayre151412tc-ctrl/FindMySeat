import tkinter as tk 
from tkinter import messagebox

root = tk.Tk()
root.title("FindMySeat")
root.geometry("900x600")
root.configure(bg="#F3F5F9")

title = tk.Label(root, text= "FindMySeat", font= ("Times New Roman", 32, "bold"), bg="#F3F5F9", fg="#1E3557")
title.pack(pady=(120, 10))

subtitle = tk.Label(root, text="Classroom Seat Reservation System", font=("Times New Roman", 16), bg="#F3F5F9", fg="#555555")
subtitle.pack(pady=10)

def get_started():
    messagebox.showinfo("FindMySeat", "We to FindMySeat!")
start_button = tk.Button(root, text="GET STARTED", font=("Arial", 14, "bold"), bg="#1E3557", fg="white", width=20, height=2, command= get_started)

start_button.pack(pady=40)
root.mainloop()
