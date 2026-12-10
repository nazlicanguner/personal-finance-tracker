import json

FILENAME = "transactions.json"


def load_transactions():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_transactions(transactions):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(transactions, file, indent=4)