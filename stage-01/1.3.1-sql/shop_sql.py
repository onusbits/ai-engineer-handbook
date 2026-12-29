# Topic: 1.3.1 SQL
# Run: uv run stage-01/1.3.1-sql/shop_sql.py
# Use case: online shop. Find customers, their orders and totals.
# Uses sqlite3 (comes with Python, no install). The SQL is the same idea in PostgreSQL.
import sqlite3

db = sqlite3.connect(":memory:")  # temporary database, gone when the script ends
db.executescript(
    """
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount INTEGER);
    INSERT INTO customers VALUES (1, 'Ravi', 'Chennai'), (2, 'Meena', 'Madurai'), (3, 'Arun', 'Chennai');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 300);
    """
)


def show(title: str, sql: str, params: tuple = ()) -> None:
    print(title)
    for row in db.execute(sql, params):
        print("  ", row)


show("1. WHERE (customers in Chennai)", "SELECT name FROM customers WHERE city = ?", ("Chennai",))
show("2. ORDER BY (biggest order first)", "SELECT id, amount FROM orders ORDER BY amount DESC")
show(
    "3. JOIN (who bought what)",
    "SELECT c.name, o.amount FROM orders o JOIN customers c ON c.id = o.customer_id",
)
show(
    "4. GROUP BY (total per customer)",
    "SELECT c.name, SUM(o.amount) FROM orders o JOIN customers c ON c.id = o.customer_id GROUP BY c.name",
)
show(
    "5. LEFT JOIN (customers with no orders also come)",
    "SELECT c.name, COUNT(o.id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.name",
)
