import tkinter as tk
from datetime import date
from json import JSONDecodeError
from math import isfinite
from tkinter import messagebox, ttk
from finance_tracker import FinanceTracker
from storage import load_transactions, save_transactions
from transaction import Transaction
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from currency_converter import CurrencyConverter

CATEGORIES = {
    "Expense": ["Groceries", "Shopping", "Transport", "Bills", "Other"],
    "Income": ["Salary", "Additional income"],
}


def update_categories(event=None):
    category_box.config(values=CATEGORIES[type_box.get()])
    category_box.current(0)


def show_transactions(transactions):
    transaction_list.delete(0, tk.END)

    for transaction in transactions:
        transaction_list.insert(
            tk.END,
            f"{transaction['date']} | {transaction['transaction_type']} | "
            f"{transaction['category']} | "
            f"{transaction['amount']:.2f} {transaction['currency']}",
        )

    current_month = date.today().isoformat()[:7]
    months = {transaction["date"][:7] for transaction in transactions}
    months.add(current_month)

    selected_month = month_box.get() or current_month
    month_box.config(values=sorted(months, reverse=True))
    month_box.set(selected_month)

    tracker = FinanceTracker(transactions)
    income, expenses, balance = tracker.monthly_summary(selected_month)

    summary_label.config(
        text=f"{selected_month} | Income: {income:,.2f} EUR | "
             f"Expenses: {expenses:,.2f} EUR\n"
             f"Balance: {balance:,.2f} EUR"
    )

    category_totals = tracker.expenses_by_category(selected_month)
    category_lines = [
        f"{category}: {amount:.2f} EUR"
        for category, amount in sorted(category_totals.items())
    ]
    category_text = "\n".join(category_lines) or "No expenses this month."
    income_totals = tracker.totals_by_category(selected_month, "Income")
    income_lines = [
        f"{category}: {amount:.2f} EUR"
        for category, amount in sorted(income_totals.items())
    ]
    income_text = "\n".join(income_lines) or "No income this month."

    category_summary_label.config(
        text=f"Income breakdown\n{income_text}\n\nExpense breakdown\n{category_text}"
    )


def save_transaction():
    try:
        amount = float(amount_entry.get().strip().replace(",", "."))
    except ValueError:
        messagebox.showerror("Invalid amount", "Enter an amount like 24.50.")
        return

    if not isfinite(amount) or amount <= 0:
        messagebox.showerror("Invalid amount", "Enter a positive amount.")
        return

    try:
        transaction_date = date.fromisoformat(date_entry.get().strip())
    except ValueError:
        messagebox.showerror("Invalid date", "Enter a date like 2026-11-25.")
        return

    currency = currency_box.get()

    try:
        exchange_rate = CurrencyConverter().get_rate_to_eur(currency)
    except RuntimeError as error:
        messagebox.showerror("Currency conversion failed", str(error))
        return

    transaction = Transaction(
        type_box.get(),
        amount,
        currency,
        category_box.get(),
        transaction_date.isoformat(),
        exchange_rate_to_eur=exchange_rate,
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

def show_expense_chart():
    try:
        totals = FinanceTracker(load_transactions()).expenses_by_month()
    except (OSError, JSONDecodeError) as error:
        messagebox.showerror("Could not load transactions", str(error))
        return

    if not totals:
        messagebox.showinfo("Monthly expenses", "No expenses to display yet.")
        return

    chart_window = tk.Toplevel(root)
    chart_window.title("Monthly expenses")

    figure = Figure(figsize=(6, 4))
    axes = figure.add_subplot(111)
    bars = axes.bar(list(totals), list(totals.values()), color="#2563EB", width=0.6)
    labels = [f"{amount:.2f} EUR" for amount in totals.values()]
    axes.bar_label(bars, labels=labels, padding=4)
    axes.margins(y=0.18)
    axes.set_axisbelow(True)
    axes.grid(axis="y", alpha=0.2)
    axes.set_xlabel("Month")
    axes.set_ylabel("Expenses (EUR)")
    axes.set_title("Monthly expenses", loc="left", fontweight="bold", pad=12)
    axes.spines["top"].set_visible(False)
    axes.spines["right"].set_visible(False)
    figure.tight_layout()

    canvas = FigureCanvasTkAgg(figure, master=chart_window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

root = tk.Tk()
root.title("Personal Finance Tracker")
root.geometry("880x600")
root.minsize(760, 500)

layout = ttk.Frame(root, padding=16)
layout.pack(fill="both", expand=True)
layout.columnconfigure(1, weight=1)
layout.rowconfigure(0, weight=1)

form = ttk.LabelFrame(layout, text="New transaction", padding=14)
form.grid(row=0, column=0, sticky="new", padx=(0, 16))

dashboard = ttk.LabelFrame(layout, text="Transactions and dashboard", padding=14)
dashboard.grid(row=0, column=1, sticky="nsew")

ttk.Label(form, text="Type").pack(anchor="w")
type_box = ttk.Combobox(form, values=["Expense", "Income"], state="readonly")
type_box.current(0)
type_box.pack(fill="x", pady=(4, 12))

ttk.Label(form, text="Amount").pack(anchor="w")
amount_entry = ttk.Entry(form)
amount_entry.pack(fill="x", pady=(4, 12))

ttk.Label(form, text="Currency").pack(anchor="w")
currency_box = ttk.Combobox(form, values=["EUR", "USD"], state="readonly")
currency_box.current(0)
currency_box.pack(fill="x", pady=(4, 12))

ttk.Label(form, text="Category").pack(anchor="w")
category_box = ttk.Combobox(form, state="readonly")
category_box.pack(fill="x", pady=(4, 12))
type_box.bind("<<ComboboxSelected>>", update_categories)
update_categories()

ttk.Label(form, text="Date (YYYY-MM-DD)").pack(anchor="w")
date_entry = ttk.Entry(form)
date_entry.insert(0, date.today().isoformat())
date_entry.pack(fill="x", pady=(4, 12))

ttk.Button(form, text="Save transaction", command=save_transaction).pack(fill="x")
status_label = ttk.Label(form, text="", wraplength=175)
status_label.pack(anchor="w", pady=(8, 0))

list_frame = ttk.Frame(dashboard)
list_frame.pack(fill="both", expand=True, pady=(0, 14))

transaction_list = tk.Listbox(list_frame, width=48, height=8)
scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=transaction_list.yview)
transaction_list.config(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
transaction_list.pack(side="left", fill="both", expand=True)

ttk.Label(dashboard, text="Dashboard month").pack(anchor="w")
month_box = ttk.Combobox(dashboard, state="readonly", width=10)
month_box.pack(anchor="w", pady=(4, 8))

style = ttk.Style(root)
style.configure("DashboardSummary.TLabel", font=("Segoe UI", 10, "bold"))

summary_label = ttk.Label(
    dashboard, text="", wraplength=465, style="DashboardSummary.TLabel"
)
summary_label.pack(anchor="w", pady=(0, 10))

category_summary_label = ttk.Label(dashboard, text="", justify="left")
category_summary_label.pack(anchor="w", pady=(0, 12))

ttk.Button(
    dashboard, text="Show expense chart", command=show_expense_chart
).pack(anchor="w")


def refresh_dashboard(event=None):
    try:
        show_transactions(load_transactions())
    except (OSError, JSONDecodeError) as error:
        messagebox.showerror("Could not load transactions", str(error))


month_box.bind("<<ComboboxSelected>>", refresh_dashboard)
refresh_dashboard()
root.mainloop()