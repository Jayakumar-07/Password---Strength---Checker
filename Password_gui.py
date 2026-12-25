import tkinter as tk
from tkinter import ttk
import re


def check_password():

    password = entry.get()

    conditions = {
        "At least 8 characters": len(password) >= 8,
        "Uppercase letter (A-Z)": bool(re.search(r"[A-Z]", password)),
        "Lowercase letter (a-z)": bool(re.search(r"[a-z]", password)),
        "Number (0-9)": bool(re.search(r"[0-9]", password)),
        "Special character (!@#$)": bool(re.search(r"[^A-Za-z0-9]", password))
    }

    score = sum(conditions.values())

    
    for widget in checklist_frame.winfo_children():
        widget.destroy()

    for condition, passed in conditions.items():

        symbol = "✓" if passed else "✗"
        color = "green" if passed else "red"

        label = tk.Label(
            checklist_frame,
            text=f"{symbol} {condition}",
            fg=color,
            font=("Arial", 10)
        )

        label.pack(anchor="w", pady=2)

    
    percentage = score * 20

    progress["value"] = percentage

    progress_label.config(
        text=f"Password Strength: {percentage}%"
    )

    
    if score <= 2:
        result.config(text="WEAK", fg="red")

    elif score <= 4:
        result.config(text="MEDIUM", fg="orange")

    else:
        result.config(text="STRONG", fg="green")


def toggle_password():

    if entry.cget("show") == "*":
        entry.config(show="")
        show_button.config(text="Hide")

    else:
        entry.config(show="*")
        show_button.config(text="Show")


def clear_password():

    entry.delete(0, tk.END)

    progress["value"] = 0

    progress_label.config(text="Password Strength: 0%")

    result.config(text="Enter a password", fg="black")

    for widget in checklist_frame.winfo_children():
        widget.destroy()

    show_button.config(text="Show")



root = tk.Tk()

root.title("Password Security Checker")

root.geometry("450x520")

root.resizable(False, False)



heading = tk.Label(
    root,
    text="PASSWORD SECURITY CHECKER",
    font=("Arial", 16, "bold")
)

heading.pack(pady=20)



entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 13),
    show="*"
)

entry.pack(pady=10)



show_button = tk.Button(
    root,
    text="Show",
    command=toggle_password
)

show_button.pack()



check_button = tk.Button(
    root,
    text="Check Password",
    command=check_password
)

check_button.pack(pady=10)



result = tk.Label(
    root,
    text="Enter a password",
    font=("Arial", 14, "bold")
)

result.pack(pady=10)



progress = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

progress.pack(pady=5)


progress_label = tk.Label(
    root,
    text="Password Strength: 0%"
)

progress_label.pack()



checklist_title = tk.Label(
    root,
    text="Security Checklist",
    font=("Arial", 12, "bold")
)

checklist_title.pack(pady=10)



checklist_frame = tk.Frame(root)

checklist_frame.pack()



clear_button = tk.Button(
    root,
    text="Clear Password",
    command=clear_password
)

clear_button.pack(pady=20)


root.mainloop()