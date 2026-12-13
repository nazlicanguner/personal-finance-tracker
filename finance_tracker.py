class FinanceTracker:
    def __init__(self, transactions):
        self.transactions = transactions

    def monthly_summary(self, year_month):
        income = 0
        expenses = 0

        for transaction in self.transactions:
            if transaction["date"][:7] != year_month:
                continue

            if transaction["transaction_type"] == "Income":
                income += transaction["amount"]
            elif transaction["transaction_type"] == "Expense":
                expenses += transaction["amount"]

        return income, expenses, income - expenses