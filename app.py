"""Tkinter graphical interface for the Password Strength Checker."""

import tkinter as tk
from tkinter import ttk

from password_checker import check_strength, estimated_entropy


class PasswordStrengthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("520x360")
        self.root.minsize(440, 320)

        main = ttk.Frame(root, padding=24)
        main.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main, text="Enter a password", font=("TkDefaultFont", 12, "bold")).pack(
            anchor="w"
        )

        password_row = ttk.Frame(main)
        password_row.pack(fill="x", pady=(8, 12))

        self.password = tk.StringVar()
        self.password_entry = ttk.Entry(
            password_row, textvariable=self.password, show="*", width=36
        )
        self.password_entry.pack(side="left", fill="x", expand=True)

        self.show_password = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            password_row,
            text="Show",
            variable=self.show_password,
            command=self.toggle_password_visibility,
        ).pack(side="right", padx=(8, 0))

        ttk.Label(main, text="Strength").pack(anchor="w")
        self.strength_label = ttk.Label(
            main, text="Not set", font=("TkDefaultFont", 13, "bold")
        )
        self.strength_label.pack(anchor="w", pady=(2, 8))

        self.progress = ttk.Progressbar(main, length=400, maximum=7)
        self.progress.pack(fill="x")

        ttk.Label(main, text="Estimated entropy").pack(anchor="w", pady=(12, 2))
        self.entropy_label = ttk.Label(main, text="0.0 bits")
        self.entropy_label.pack(anchor="w")

        ttk.Label(main, text="Suggestions").pack(anchor="w", pady=(12, 2))
        self.suggestions = tk.Text(main, height=5, width=55, wrap="word")
        self.suggestions.pack(fill="both", expand=True)
        self.suggestions.configure(state="disabled")

        self.password.trace_add("write", lambda *_: self.update_strength())
        self.update_strength()

    def toggle_password_visibility(self):
        self.password_entry.configure(show="" if self.show_password.get() else "*")

    def update_strength(self):
        password = self.password.get()
        strength, suggestions = check_strength(password)
        entropy = estimated_entropy(password)

        colors = {
            "Not set": "#666666",
            "Weak": "#c62828",
            "Moderate": "#ef6c00",
            "Strong": "#2e7d32",
            "Very Strong": "#1565c0",
        }
        self.strength_label.configure(text=strength, foreground=colors[strength])

        progress_values = {
            "Not set": 0,
            "Weak": 2,
            "Moderate": 4,
            "Strong": 6,
            "Very Strong": 7,
        }
        self.progress["value"] = progress_values[strength]
        self.entropy_label.configure(text=f"{entropy:.1f} bits")

        self.suggestions.configure(state="normal")
        self.suggestions.delete("1.0", tk.END)
        self.suggestions.insert(tk.END, "\n".join(f"- {item}" for item in suggestions))
        self.suggestions.configure(state="disabled")


def main():
    root = tk.Tk()
    PasswordStrengthApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
