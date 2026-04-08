import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime

FILE_NAME = "emulate_registrations.csv"

class EmulateRegistrationSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Emulate Fest Registration System")
        self.root.geometry("1100x650")
        self.root.configure(bg="#1e1e2f")

        # ---------- STYLE ----------
        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
                        background="#2b2b3c",
                        foreground="white",
                        rowheight=28,
                        fieldbackground="#2b2b3c",
                        font=("Segoe UI", 10))

        style.configure("Treeview.Heading",
                        background="#3b3b5c",
                        foreground="white",
                        font=("Segoe UI", 11, "bold"))

        # ---------- SIDEBAR ----------
        sidebar = tk.Frame(root, bg="#111827", width=220)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar,
                 text="🎉 EMULATE PANEL",
                 bg="#111827",
                 fg="white",
                 font=("Segoe UI", 16, "bold")).pack(pady=20)

        tk.Button(sidebar, text="Add Entry", bg="#22c55e", fg="white",
                  font=("Segoe UI", 11, "bold"), width=18,
                  command=self.save_record).pack(pady=10)

        tk.Button(sidebar, text="Refresh", bg="#3b82f6", fg="white",
                  font=("Segoe UI", 11, "bold"), width=18,
                  command=self.load_records).pack(pady=10)

        tk.Button(sidebar, text="Clear Fields", bg="#ef4444", fg="white",
                  font=("Segoe UI", 11, "bold"), width=18,
                  command=self.clear_fields).pack(pady=10)

        tk.Button(sidebar, text="Delete Selected", bg="#f59e0b", fg="white",
                  font=("Segoe UI", 11, "bold"), width=18,
                  command=self.delete_record).pack(pady=10)

        # ---------- MAIN AREA ----------
        main_frame = tk.Frame(root, bg="#1e1e2f")
        main_frame.pack(side="right", fill="both", expand=True)

        # ---------- INPUT CARD ----------
        card = tk.Frame(main_frame, bg="#2b2b3c")
        card.pack(padx=20, pady=20, fill="x")

        labels = [
            "Participant Name",
            "Participant Type",
            "Event Type",
            "Event",
            "Enrollment Number"
        ]

        for i, text in enumerate(labels):
            tk.Label(card,
                     text=text,
                     bg="#2b2b3c",
                     fg="white",
                     font=("Segoe UI", 11)).grid(row=i, column=0, padx=15, pady=10, sticky="w")

        self.name = tk.Entry(card, bg="#1e1e2f", fg="white", width=30)
        self.name.grid(row=0, column=1, padx=10, pady=10)

        self.participant_type = ttk.Combobox(card,
                                             values=["Individual", "Group"],
                                             width=28)
        self.participant_type.grid(row=1, column=1, padx=10, pady=10)

        self.event_type = ttk.Combobox(card,
                                      values=["Technical Event", "Non-Technical Event", "Fun Event"],
                                      width=28)
        self.event_type.grid(row=2, column=1, padx=10, pady=10)

        self.event = ttk.Combobox(card,
                                 values=["Gaming", "Coding", "Singing", "Dance", "Quiz", "Drama", "Treasure Hunt"],
                                 width=28)
        self.event.grid(row=3, column=1, padx=10, pady=10)

        self.enrollment = tk.Entry(card, bg="#1e1e2f", fg="white", width=30)
        self.enrollment.grid(row=4, column=1, padx=10, pady=10)

        # ---------- TABLE ----------
        table_frame = tk.Frame(main_frame, bg="#2b2b3c")
        table_frame.pack(padx=20, pady=10, fill="both", expand=True)

        cols = ("Date", "Name", "Type", "Event Type", "Event", "Enrollment")

        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.create_file_if_not_exists()
        self.load_records()

    # ---------- FILE ----------
    def create_file_if_not_exists(self):
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Name", "Type", "Event Type", "Event", "Enrollment"])

    # ---------- SAVE ----------
    def save_record(self):
        values = [
            self.name.get(),
            self.participant_type.get(),
            self.event_type.get(),
            self.event.get(),
            self.enrollment.get()
        ]

        if not all(values):
            messagebox.showerror("Error", "Fill all fields")
            return

        row = [datetime.now().strftime("%d-%m-%Y %H:%M")] + values

        try:
            with open(FILE_NAME, "a", newline="") as file:
                csv.writer(file).writerow(row)

            messagebox.showinfo("Success", "Registration added")

            self.load_records()
            self.clear_fields()

        except Exception as e:
            messagebox.showerror("Error", f"Failed\n{e}")

    # ---------- LOAD ----------
    def load_records(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        if not os.path.exists(FILE_NAME):
            return

        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if row:
                    self.tree.insert("", "end", values=row)

    # ---------- DELETE ----------
    def delete_record(self):
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning("Warning", "Select a record")
            return

        confirm = messagebox.askyesno("Confirm", "Delete this record?")
        if not confirm:
            return

        item = self.tree.item(selected_item)
        values = item["values"]

        self.tree.delete(selected_item)

        updated_rows = []

        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                if row != values:
                    updated_rows.append(row)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(updated_rows)

        messagebox.showinfo("Success", "Deleted successfully")

    # ---------- CLEAR ----------
    def clear_fields(self):
        self.name.delete(0, tk.END)
        self.participant_type.set("")
        self.event_type.set("")
        self.event.set("")
        self.enrollment.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = EmulateRegistrationSystemGUI(root)
    root.mainloop()
