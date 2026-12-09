class Transaction:
    def __init__(self, transaction_type, amount, currency, category, date, description=""):
        self.transaction_type = transaction_type
        self.amount = amount
        self.currency = currency
        self.category = category
        self.date = date
        self.description = description



transaction = Transaction("Expense", 24.50, "EUR", "Groceries", "2026-12-09", "Weekly groceries")
print(transaction.transaction_type)
print(transaction.amount)
print(transaction.currency)
print(transaction.category)
print(transaction.date)
print(transaction.description)