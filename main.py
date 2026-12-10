import tkinter as tk
from datetime import date
from json import JSONDecodeError
from math import isfinite
from tkinter import messagebox, ttk

from storage import load_transactions, save_transactions
from transaction import Transaction


def show_transactions(transactions):
    transaction_list.delete(0, tk.END)

    for transaction in transactions:
        transaction_list.insert(
            tk.END,
            f"{transaction['date']} | {transaction['category']} | "
            f"{transaction['amount']:.2f} {transaction['currency']}",
        )


def save_expense():
    try:
        amount = float(amount_entry.get().strip().replace(",", "."))
    except ValueError:
        messagebox.showerror("Invalid amount", "Enter an amount like 24.50.")
        return

    if not isfinite(amount) or amount <= 0:
        messagebox.showerror("Invalid amount", "Enter a positive amount.")
        return

    transaction = Transaction(
        "Expense", amount, "EUR", category_box.get(), date.today().isoformat()
    )

    try:
        transactions = load_transactions()
        transactions.append(transaction.to_dict())
        save_transactions(transactions)
    except (OSError, JSONDecodeError) as error:
        messagebox.showerror("Save failed", str(error))
        return

    amount_entry.delete(0, tk.END)
    status_label.config(text=f"Saved. Total records: {len(transactions)}")
    show_transactions(transactions)


root = tk.Tk()
root.title("Personal Finance Tracker")

ttk.Label(root, text="Amount (EUR)").pack(pady=(12, 4))
amount_entry = ttk.Entry(root)
amount_entry.pack()

ttk.Label(root, text="Category").pack(pady=(8, 4))
category_box = ttk.Combobox(
    root,
    values=["Groceries", "Shopping", "Transport", "Bills", "Other"],
    state="readonly",
)
category_box.current(0)
category_box.pack()

ttk.Button(root, text="Save expense", command=save_expense).pack(pady=12)
status_label = ttk.Label(root, text="")
status_label.pack(pady=(0, 12))

transaction_list = tk.Listbox(root, width=48)
transaction_list.pack(padx=12, pady=(0, 12))

try:
    show_transactions(load_transactions())
except (OSError, JSONDecodeError) as error:
    messagebox.showerror("Could not load transactions", str(error))

root.mainloop()