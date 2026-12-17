import csv
import sqlite3
from datetime import date

conn= sqlite3.connect("expenses.db")
print('Database connected!')

cursor= conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT, amount REAL, category TEXT, description TEXT, date TEXT)"""
)

cursor.execute("PRAGMA table_info(expenses)")
columns = [column[1] for column in cursor.fetchall()]

if "date" not in columns:
    cursor.execute("ALTER TABLE expenses ADD COLUMN date TEXT")
    conn.commit()
    print("Database updated successfully!")

conn.commit()
print('Database Created')

def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    cat = input("Enter category: ")
    desc = input("Enter description: ")
    expense_date=date.today().strftime("%d-%m-%Y")

    cursor.execute(
        "INSERT INTO expenses (amount, category, description, date) VALUES(?, ?, ?,?)",
        (amount,cat,desc,expense_date)
    )


    conn.commit()
    print('Expense added!')


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    print("\nID    Amount    Category       Description                   Date")
    print("-" * 80)

    for expense in expenses:
        print(expense[0], "   ₹", expense[1], "   ", expense[2], "   ", expense[3],"    ",expense[4])

def cat_summ():
    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    results=cursor.fetchall()

    print("\nCategory Summary")
    print("-"*30)

    for category, total in results:
        print(category,"₹", total)


def delete_expense():
    while True:
        try:
            expense_id = int(input("Enter the ID of the expense to delete: "))
            break
        except ValueError:
            print("Please enter a valid ID.")

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )


    conn.commit()

    if cursor.rowcount>0:
    
        print("Expense deleted!")

    else:
        print("No expense found with that ID.")


def edit_exp():
    try:
        expense_id= int(input("Enter expense ID to edit: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    cursor.execute(
        "SELECT * FROM expenses WHERE ID =?",
        (expense_id,)
    )

    expense= cursor.fetchone()

    if expense is None:
        print("Expense not found!!!")
        return

    print("Current expense: ",expense)

    try:
        amount=float(input("Enter New Aount: "))
        if amount<=0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Invalid Amount!!!")

    cat=input("Enter new category:")
    desc=input('Enter new description: ')

    cursor.execute("""
    UPDATE expenses SET amount=?,category=?,description=?
    WHERE id=?""",(amount,cat,desc,expense_id))

    conn.commit()
    print("Expense Updated Successfully")
    

def monthly_report():

    month=input('Enter month (MM-YYYY)')

    try:
        month_num,year_num=map(int,month.split("-"))

        if not 1<=month_num<=12 or year_num <1:
            raise ValueError

    except ValueError:
        print("Invalid format! Use MM-YYYY, e.g. 09-2026.")
        return
    
    cursor.execute("SELECT date, amount FROM expenses")
    expenses=cursor.fetchall()

    total=0

    for expense_date, amount in expenses:
        if expense_date:
            parts=expense_date.split("-")

            if len(parts)==3:
                if parts[1]==f"{month_num:02d}" and parts[2]==str(year_num):
                    total+=amount


    print(f"Total spent in {month}: ₹{total:.2f}")

def export_csv():
    cursor.execute("SELECT * FROM expenses")
    expenses=cursor.fetchall()

    with open("expenses-export.csv", "w",newline="",encoding="utf-8-sig") as file:
        writer=csv.writer(file)

        writer.writerow(["ID","Amount","Category","Description","Date"])
        writer.writerows(expenses)

    print("Expenses exported to expenses_export.csv!")


while True:
    print("\n=====EXPENSE TRACKER=====")
    print("1. Add Expense")
    print("2. View expenses")
    print("3. Delete expense")
    print("4. Show Total")
    print("5. Category Summary")
    print("6. Edit Expense")
    print("7. Monthly Report")
    print("8. Export to Excel")
    print("9. Exit")


    choice= input("Enter your choice: ")

    if choice=="1":
        add_expense()

    elif choice=="2":
        view_expenses()

    elif choice=="3":
        delete_expense()
        
    elif choice=="4":

        cursor.execute("SELECT SUM(amount) FROM expenses")
        total=cursor.fetchone()[0]
        print("Total:", total)

    elif choice=="5":
        cat_summ()

    elif choice=="6":
        edit_exp()
    
    elif choice=="7":
        monthly_report()
    
    elif choice=="8":
        export_csv()
    
    elif choice=="9":
        print("Goodbye!!")
        break

    else:
        print('Invalid choice!')