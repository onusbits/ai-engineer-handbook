# Saved from the old handbook lesson (kept here so nothing is lost).
from decimal import Decimal

# model kudutha JSON maari oru sample
invoice = {
    "vendor": "ABC Traders",
    "items": [
        {"name": "Pen", "qty": 10, "price": "12.50"},
        {"name": "Book", "qty": 2, "price": "80.00"},
    ],
    "total": "295.00",
}

def check(doc):
    problems = []
    if not doc.get("vendor"):
        problems.append("vendor illa")
    items_sum = sum(i["qty"] * Decimal(i["price"]) for i in doc["items"])
    if items_sum != Decimal(doc["total"]):
        problems.append(f"total mismatch: items {items_sum}, total {doc['total']}")
    return problems

problems = check(invoice)
print("HUMAN REVIEW:" if problems else "OK", problems)
