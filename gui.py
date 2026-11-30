import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from database import (
    list_members,
    add_member,
    find_member,
    update_visits,
    remove_member,
)
from logic import calculate_fee, calculate_end_date
from reports import generate_report


class GymApp:
    def __init__(self, window, rejected):
        self.window = window
        self.rejected = rejected

        self.window.title("Riverside Gym Management System")
        self.window.geometry("1000x650")

        self.create_widgets()
        self.refresh_members()

    def create_widgets(self):
        heading = tk.Label(
            self.window,
            text="RIVERSIDE GYM MANAGEMENT SYSTEM",
            font=("Arial", 18, "bold"),
        )
        heading.pack(pady=15)

        form = tk.Frame(self.window)
        form.pack(pady=10)

        tk.Label(form, text="Member ID").grid(row=0, column=0, padx=5)
        self.id_entry = tk.Entry(form)
        self.id_entry.grid(row=0, column=1, padx=5)

        tk.Label(form, text="Name").grid(row=0, column=2, padx=5)
        self.name_entry = tk.Entry(form)
        self.name_entry.grid(row=0, column=3, padx=5)

        tk.Label(form, text="Plan").grid(row=1, column=0, padx=5, pady=10)
        self.plan_box = ttk.Combobox(
            form,
            values=["Basic", "Standard", "Premium"],
            state="readonly",
        )
        self.plan_box.grid(row=1, column=1, padx=5)
        self.plan_box.set("Basic")

        tk.Label(form, text="Join Date (YYYY-MM-DD)").grid(row=1, column=2, padx=5)
        self.date_entry = tk.Entry(form)
        self.date_entry.grid(row=1, column=3, padx=5)
        self.date_entry.insert(0, str(date.today()))

        tk.Label(form, text="Visits").grid(row=2, column=0, padx=5)
        self.visits_entry = tk.Entry(form)
        self.visits_entry.grid(row=2, column=1, padx=5)

        buttons = tk.Frame(self.window)
        buttons.pack(pady=15)

        button_specs = [
            ("Add Member", self.add_new_member),
            ("Find Member", self.search_member),
            ("Change Visits", self.change_member_visits),
            ("Remove Member", self.delete_member),
            ("Refresh", self.refresh_members),
            ("Total Fees", self.show_total_fees),
            ("Create Report + ZIP", self.create_report),
            ("Clear Fields", self.clear_fields),
        ]

        for index, (label, command) in enumerate(button_specs):
            row = 0 if index < 5 else 1
            column = index if index < 5 else index - 5
            tk.Button(buttons, text=label, command=command).grid(
                row=row,
                column=column,
                padx=5,
                pady=5,
            )

        columns = (
            "ID",
            "Name",
            "Plan",
            "Join Date",
            "End Date",
            "Visits",
            "Fee",
        )
        self.table = ttk.Treeview(self.window, columns=columns, show="headings")

        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=125, anchor="center")

        self.table.pack(fill="both", expand=True, padx=15, pady=15)

    def refresh_members(self):
        for item in self.table.get_children():
            self.table.delete(item)

        for member in list_members():
            member_id, name, plan, date_text, visits = member
            join_date = date.fromisoformat(date_text)
            end_date = calculate_end_date(join_date)
            fee = calculate_fee(plan, visits)

            self.table.insert(
                "",
                "end",
                values=(
                    member_id,
                    name,
                    plan,
                    join_date,
                    end_date,
                    visits,
                    f"R{fee:.2f}",
                ),
            )

    def add_new_member(self):
        try:
            member_id = self.id_entry.get().strip()
            name = self.name_entry.get().strip()
            plan = self.plan_box.get()
            join_date = date.fromisoformat(self.date_entry.get().strip())
            visits = int(self.visits_entry.get())

            if not member_id or not name:
                raise ValueError("ID and name are required.")
            if plan not in ["Basic", "Standard", "Premium"]:
                raise ValueError("Choose a valid plan.")
            if visits < 0:
                raise ValueError("Visits cannot be negative.")

            member = {
                "member_id": member_id,
                "name": name,
                "plan": plan,
                "join_date": join_date,
                "visits": visits,
            }

            success, message = add_member(member)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members()
                self.clear_fields()
            else:
                messagebox.showerror("Error", message)

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def search_member(self):
        member_id = self.id_entry.get().strip()
        if not member_id:
            messagebox.showerror("Error", "Enter a member ID.")
            return

        member = find_member(member_id)
        if member is None:
            messagebox.showinfo("Search", "Member not found.")
            return

        self.clear_fields()
        self.id_entry.insert(0, member[0])
        self.name_entry.insert(0, member[1])
        self.plan_box.set(member[2])
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, member[3])
        self.visits_entry.insert(0, str(member[4]))
        messagebox.showinfo("Search", "Member found.")

    def change_member_visits(self):
        member_id = self.id_entry.get().strip()
        try:
            visits = int(self.visits_entry.get())
            success, message = update_visits(member_id, visits)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members()
            else:
                messagebox.showerror("Error", message)
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid whole number of visits.",
            )

    def delete_member(self):
        member_id = self.id_entry.get().strip()
        if not member_id:
            messagebox.showerror("Error", "Enter a member ID.")
            return

        answer = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to remove this member?",
        )
        if answer:
            success, message = remove_member(member_id)
            if success:
                messagebox.showinfo("Success", message)
                self.refresh_members()
                self.clear_fields()
            else:
                messagebox.showerror("Error", message)

    def show_total_fees(self):
        total = sum(
            calculate_fee(member[2], member[4])
            for member in list_members()
        )
        messagebox.showinfo(
            "Total Fees",
            f"Total membership fees: R{total:.2f}",
        )

    def create_report(self):
        total = generate_report(self.rejected)
        if total is not None:
            messagebox.showinfo(
                "Report",
                "Report and ZIP backup created successfully.",
            )

    def clear_fields(self):
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.plan_box.set("Basic")
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, str(date.today()))
        self.visits_entry.delete(0, tk.END)


if __name__ == "__main__":
    rejected = []
    root = tk.Tk()
    app = GymApp(root, rejected)
    root.mainloop()