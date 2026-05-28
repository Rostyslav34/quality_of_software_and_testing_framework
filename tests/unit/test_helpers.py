import pytest
from utils.helpers import validate_email, format_currency

def test_validate_email_success():
    assert validate_email("test@example.com") is True
    assert validate_email("user.name@domain.com") is True

def test_validate_email_invalid():
    assert validate_email("invalid-email") is False
    assert validate_email("") is False

def test_format_currency_success():
    assert format_currency(150.5) == "$150.50"
    assert format_currency(0, "€") == "€0.00"

def test_format_currency_error():
    with pytest.raises(ValueError, match="Amount cannot be negative"):
        format_currency(-25.0)