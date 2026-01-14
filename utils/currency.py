# utils/currency.py

CURRENCY_SYMBOLS = {
    "TRY": "₺",
    "USD": "$",
    "EUR": "€",
    "GBP": "£"
}

def get_currency_symbol(code: str) -> str:
    return CURRENCY_SYMBOLS.get(code, code)
