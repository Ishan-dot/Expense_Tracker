import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import date

conn=sqlite3.connect("expenses.db")
cursor=conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    description TEXT,
    date TEXT
    )

""")
conn.commit()


root=tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")
root.configure(bg="#1e1e2e")

tk.Label(
    root,
    text="Expense Tracker",
    font=("Arial",22,"bold"),
    bg="#1e1e2e",
    fg="white"

).pack(pady=20)

tk.Label(root,text="Amount (₹)",bg="#1e1e2e",fg="white").pack()
amount_entry=tk.Entry(root,font=("Arial",12))
amount_entry.pack(pady=5)

tk.Label(root, text="Category",bg="#1e1e2e",fg="white").pack()
cat_entry=tk.Entry(root,font=("Arial",12))
cat_entry.pack(pady=5)

tk.Label(root,text="Description",bg="#1e1e2e",fg="white").pack()
desc_entry=tk.Entry(root,font=("Arial",12))
desc_entry.pack(pady=5)


def add_expense():
    try:
        amount=float(amount_entry.get())

        if amount<=0:
            messagebox.showerror("Invalid Amount", "Amount must be greater than Zero!")
            return

    except ValueError:
        messagebox.showerror("Invalid Amount", "Please enter a valid number!")
        return

    cat=cat_entry.get().strip()
    desc=desc_entry.get().strip()


    if not cat or not desc:
        messagebox.showerror(
            "Missing Information",
            "Please enter both category and description."
        )
        return

    expense_date=date.today().strftime("%d-%m-%Y")

    cursor.execute("""
    INSERT INTO expenses (amount,category,description,date)
    VALUES (?,?,?,?)
    """,(amount,cat,desc,expense_date))

    conn.commit()

    messagebox.showinfo("Success", "Expense added successfully!")

    amount_entry.delete(0,tk.END)
    
    