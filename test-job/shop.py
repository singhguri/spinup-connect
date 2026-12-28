"""Prices for a small shop. Amounts are in cents."""


def total(items, code=None):
    """Sum of price * qty, minus the discount for `code`."""
    s = sum(i["price"] * i["qty"] for i in items)
    if code:
        s = discount(s, code)
    return s + shipping(s)


CODES = {"TEN": 10, "HALF": 50}


def discount(s, code):
    return s - s * CODES[code] // 10


def shipping(s):
    """Free from 50 dollars, otherwise 6.99."""
    return 0 if s > 5000 else 699
