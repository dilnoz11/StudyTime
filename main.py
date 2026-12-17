
import tkinter as tk
from tkinter import messagebox
import json
import os


class StudyTime:
    def __init__(self, root):
        self.root = root
        self.root.title("StudyTime - Tracker")
        self.root.geometry("500x600")
        self.root.configure(bg="#172033")
        self.root.resizable(False, False)

        self.sessions = []
        self.filename = "sessions.json"

        self.create_widgets()
        self.load_data()
        self.update_total()

    def create_widgets(self):
        tk.Label(
            self.root,
            text="STUDY TIME",
            font=("Arial", 24, "bold"),
            bg="#172033",
            fg="white"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text="Track your learning progress",
            font=("Arial", 11),
            bg="#172033",
            fg="#AAB5CC"
        ).pack()

        self.subject_entry = tk.Entry(
            self.root, font=("Arial", 13), justify="center"
        )
        self.subject_entry.pack(pady=12, ipadx=30, ipady=8)

        self.time_entry = tk.Entry(
            self.root, font=("Arial", 13), justify="center"
        )
        self.time_entry.pack(pady=8, ipadx=30, ipady=8)

        tk.Button(
            self.root,
            text="ADD SESSION",
            font=("Arial", 11, "bold"),
            bg="#4776E6",
            fg="white",
            command=self.add_session
        ).pack(pady=12, ipadx=40, ipady=7)

        self.listbox = tk.Listbox(
            self.root,
            font=("Arial", 11),
            width=43,
            height=10,
            bg="#26334D",
            fg="white",
            selectbackground="#4776E6"
        )
        self.listbox.pack(pady=15)

        self.total_label = tk.Label(
            self.root,
            text="Total: 0 minutes",
            font=("Arial", 16, "bold"),
            bg="#172033",
            fg="#63D6A5"
        )
        self.total_label.pack(pady=10)

        tk.Button(
            self.root,
            text="DELETE SELECTED",
            command=self.delete_session,
            bg="#D9534F",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    def add_session(self):
        subject = self.subject_entry.get().strip()
        time = self.time_entry.get().strip()

        if not subject or not time:
            messagebox.showwarning("Warning", "Fill in both fields!")
            return

        try:
            minutes = int(time)
            if minutes <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "Enter a positive whole number!"
            )
            return

        self.sessions.append({
            "subject": subject,
            "minutes": minutes
        })

        self.save_data()
        self.refresh_list()
        self.update_total()

        self.subject_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)

    def delete_session(self):
        selected = self.listbox.curselection()

        if not selected:
            messagebox.showwarning("Warning", "Select a session first!")
            return

        self.sessions.pop(selected[0])
        self.save_data()
        self.refresh_list()
        self.update_total()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)

        for session in self.sessions:
            text = (
                f"{session['subject']} - "
                f"{session['minutes']} min"
            )
            self.listbox.insert(tk.END, text)

    def update_total(self):
        total = sum(
            session["minutes"]
            for session in self.sessions
        )

        self.total_label.config(
            text=f"Total: {total} minutes"
        )

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(self.sessions, file, indent=4)

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    self.sessions = json.load(file)
            except (json.JSONDecodeError, OSError):
                self.sessions = []

        self.refresh_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudyTime(root)
    root.mainloop()
