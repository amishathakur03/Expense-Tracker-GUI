import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# Database setup
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY,
    amount REAL,
    category TEXT,
    description TEXT,
    date TEXT
)
""")
conn.commit()

# Functions
def add_expense():
    amount = amount_entry.get()
    category = category_entry.get()
    desc = desc_entry.get()
    date = datetime.now().strftime("%Y-%m-%d")

    if amount == "" or category == "":
        messagebox.showerror("Error", "Amount and Category required")
        return

    cursor.execute(
        "INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
        (float(amount), category, desc, date)
    )
    conn.commit()
    messagebox.showinfo("Success", "Expense Added")
    view_expenses()

def view_expenses():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)

def delete_expense():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select a record")
        return

    expense_id = tree.item(selected[0])["values"][0]
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    view_expenses()
    messagebox.showinfo("Deleted", "Expense removed")

# GUI
root = tk.Tk()
root.title("Expense Tracker")

# Form
tk.Label(root, text="Amount").grid(row=0, column=0)
amount_entry = tk.Entry(root)
amount_entry.grid(row=0, column=1)

tk.Label(root, text="Category").grid(row=1, column=0)
category_entry = tk.Entry(root)
category_entry.grid(row=1, column=1)

tk.Label(root, text="Description").grid(row=2, column=0)
desc_entry = tk.Entry(root)
desc_entry.grid(row=2, column=1)

tk.Button(root, text="Add Expense", command=add_expense).grid(row=3, column=0, columnspan=2)

# Table
columns = ("ID", "Amount", "Category", "Description", "Date")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)

tree.grid(row=4, column=0, columnspan=2)

tk.Button(root, text="Delete Selected", command=delete_expense).grid(row=5, column=0, columnspan=2)

view_expenses()
root.mainloop()
