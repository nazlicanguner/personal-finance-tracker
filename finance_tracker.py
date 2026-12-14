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
                income += transaction.get("amount_eur", transaction["amount"])
            elif transaction["transaction_type"] == "Expense":
                expenses += transaction.get("amount_eur", transaction["amount"])

        return income, expenses, income - expenses

    def expenses_by_month(self):
        totals = {}

        for transaction in self.transactions:
            if transaction["transaction_type"] == "Expense":
                month = transaction["date"][:7]
                amount_eur = transaction.get("amount_eur", transaction["amount"])
                totals[month] = totals.get(month, 0) + amount_eur

        return dict(sorted(totals.items()))

    def expenses_by_category(self, year_month):
        return self.totals_by_category(year_month, "Expense")

    def totals_by_category(self, year_month, transaction_type):
        totals = {}

        for transaction in self.transactions:
            if transaction["transaction_type"] != transaction_type:
                continue

            if transaction["date"][:7] != year_month:
                continue

            category = transaction["category"]
            if transaction_type == "Income" and category in ("Other", "Freelance"):
                category = "Additional income"
            amount_eur = transaction.get("amount_eur", transaction["amount"])
            totals[category] = totals.get(category, 0) + amount_eur

        return totals