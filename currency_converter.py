from math import isfinite

import requests


class CurrencyConverter:
    def get_rate_to_eur(self, currency):
        if currency == "EUR":
            return 1.0

        url = f"https://api.frankfurter.dev/v2/rate/{currency}/EUR"

        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            rate = float(response.json()["rate"])
        except (requests.RequestException, KeyError, TypeError, ValueError) as error:
            raise RuntimeError(f"Could not get the {currency} to EUR rate.") from error

        if not isfinite(rate) or rate <= 0:
            raise RuntimeError("The exchange rate is invalid.")

        return rate