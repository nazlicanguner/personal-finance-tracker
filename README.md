# Personal Finance Tracker

A Python desktop application for recording income and expenses and reviewing monthly spending. The application uses Tkinter for the interface, JSON for local storage, and Matplotlib for charts.

## Features

- Record dated income and expense transactions by category.
- Review monthly income, expenses, balance, and category breakdowns.
- View a bar chart of monthly expenses.
- Record transactions in EUR or USD. The transaction list shows the original currency, while summaries and charts use EUR. USD conversion uses the Frankfurter API and requires an internet connection.

## Run on Windows

The setup below was tested with Python 3.14 and PowerShell. Run the commands from a folder where you want to clone the project.

```powershell
git clone https://github.com/nazlicanguner/personal-finance-tracker.git
cd personal-finance-tracker
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The application starts with an empty transaction list on a fresh install. Saving the first transaction creates `transactions.json` in the project folder. Saved transactions are loaded when the application opens again.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Desktop interface, input validation, and chart display |
| `transaction.py` | Transaction model and EUR amount calculation |
| `finance_tracker.py` | Monthly totals and category breakdowns |
| `storage.py` | JSON file reading and writing |
| `currency_converter.py` | Exchange-rate requests to the Frankfurter API |