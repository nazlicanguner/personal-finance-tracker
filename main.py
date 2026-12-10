import json

from transaction import Transaction

transaction = Transaction("Expense", 24.50, "EUR", "Groceries", "2026-12-09")

with open("demo_transaction.json", "w", encoding="utf-8") as file:
    json.dump(transaction.to_dict(), file, indent=4)

with open("demo_transaction.json", "r", encoding="utf-8") as file:
    saved_transaction = json.load(file)

print(saved_transaction["category"])