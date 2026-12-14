class Transaction:
    def __init__(self, transaction_type, amount, currency, category, date,
        description="", exchange_rate_to_eur=1.0,):
        self.transaction_type = transaction_type
        self.amount = amount
        self.currency = currency
        self.category = category
        self.date = date
        self.description = description
        self.exchange_rate_to_eur = exchange_rate_to_eur
        self.amount_eur = round(amount * exchange_rate_to_eur, 2)

    def to_dict(self):
        return {
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "currency": self.currency,
            "category": self.category,
            "date": self.date,
            "description": self.description,
            "exchange_rate_to_eur": self.exchange_rate_to_eur,
            "amount_eur": self.amount_eur,
        }