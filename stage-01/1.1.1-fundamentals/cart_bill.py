# Topic: 1.1.1 Python Fundamentals
# Run: uv run stage-01/1.1.1-fundamentals/cart_bill.py
# Use case: bill for an online shopping cart (no API, no key needed)

GST_RATE = 0.18  # CAPS name = constant, we never change it

# A cart is a list of dicts: each dict is one product line
cart = [
    {"name": "Keyboard", "price": 1200, "qty": 1},
    {"name": "Mouse", "price": 450, "qty": 2},
    {"name": "Cable", "price": 150, "qty": 3},
]


def line_total(item: dict) -> int:
    """Price x quantity for one cart line."""
    return item["price"] * item["qty"]


def add_item(cart: list, name: str, price: int, qty: int = 1) -> None:
    """Add a product. qty has a default value, so it is optional."""
    cart.append({"name": name, "price": price, "qty": qty})


def bad_add(name, bucket=[]):  # TRAP: the default list is created only once
    bucket.append(name)
    return bucket


def main() -> None:
    add_item(cart, "Webcam", 2000)  # qty not given, so it is 1

    totals = [line_total(i) for i in cart]                 # list comprehension
    subtotal = sum(totals)
    gst = round(subtotal * GST_RATE, 2)
    qty_by_name = {i["name"]: i["qty"] for i in cart}      # dict comprehension
    costly = [i["name"] for i in cart if i["price"] >= 1000]  # with a filter

    first, *others = cart                                  # unpacking
    print(f"First item : {first['name']}, other items: {len(others)}")
    print(f"Quantities : {qty_by_name}")
    print(f"Costly     : {costly}")
    print(f"Subtotal   : {subtotal}")
    print(f"GST (18%)  : {gst}")
    print(f"Total      : {subtotal + gst}")

    # The trap: the second call remembers the first call's data
    print(bad_add("a"))
    print(bad_add("b"))


if __name__ == "__main__":
    main()
