# The code we want to test (1.1.6)
def add_gst(amount: float, rate: float = 0.18) -> float:
    if amount < 0:
        raise ValueError("amount cannot be negative")
    return round(amount * (1 + rate), 2)
