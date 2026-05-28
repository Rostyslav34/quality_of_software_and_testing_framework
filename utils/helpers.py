def validate_email(email):
    if not email or "@" not in email or "." not in email:
        return False
    return len(email.strip()) > 5

def format_currency(amount, currency_symbol="$"):
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return f"{currency_symbol}{amount:.2f}"