# Topic: 1.2.6 API design
# Run: uv run stage-01/1.2.6-api-design/design_rules.py
# Use case: good APIs answer in the same shape every time (pages + clear errors)
ITEMS = [f"product-{n}" for n in range(1, 26)]  # pretend 25 rows in a database


def list_products(page: int = 1, size: int = 10) -> dict:
    """Pagination: never send 10,000 rows at once."""
    start = (page - 1) * size
    return {
        "data": ITEMS[start : start + size],
        "page": page,
        "size": size,
        "total": len(ITEMS),
        "has_next": start + size < len(ITEMS),
    }


def error(status: int, code: str, message: str) -> dict:
    """One error shape for the whole API, so the frontend can handle it easily."""
    return {"status": status, "error": {"code": code, "message": message}}


def get_product(product_id: int) -> dict:
    if product_id < 1 or product_id > len(ITEMS):
        return error(404, "PRODUCT_NOT_FOUND", f"No product with id {product_id}")
    return {"status": 200, "data": ITEMS[product_id - 1]}


def main() -> None:
    print("GET /v1/products?page=3&size=10 ->", list_products(page=3))
    print("GET /v1/products/5   ->", get_product(5))
    print("GET /v1/products/99  ->", get_product(99))


if __name__ == "__main__":
    main()
