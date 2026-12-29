# Topic: 1.1.4 Type hints
# Run: uv run stage-01/1.1.4-type-hints/typed_orders.py
# Optional check: uv run mypy stage-01/1.1.4-type-hints/typed_orders.py
from dataclasses import dataclass


@dataclass
class Order:
    order_id: int
    customer: str
    amount: float
    coupon: str | None = None  # str or None (optional value)


def total_after_coupon(order: Order, discount_percent: int = 10) -> float:
    """Return the amount after discount, if the order has a coupon."""
    if order.coupon is None:
        return order.amount
    return order.amount * (100 - discount_percent) / 100


def names_of(orders: list[Order]) -> list[str]:
    return [o.customer for o in orders]


def main() -> None:
    orders = [Order(1, "Ravi", 1000.0, "NEW10"), Order(2, "Meena", 500.0)]
    print(names_of(orders))
    for o in orders:
        print(o.order_id, total_after_coupon(o))
    # total_after_coupon("abc")  # mypy would show an error here: str is not Order


if __name__ == "__main__":
    main()
