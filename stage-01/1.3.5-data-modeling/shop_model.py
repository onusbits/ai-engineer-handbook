# Topic: 1.3.5 Data modeling
# Run: uv run stage-01/1.3.5-data-modeling/shop_model.py
# Use case: shop with customers, products and orders.
# Idea: store each fact ONCE, and connect tables with ids (foreign keys).
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")  # sqlite needs this to enforce foreign keys
db.executescript(
    """
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE);
    CREATE TABLE products  (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL);
    -- one customer has many orders (one-to-many)
    CREATE TABLE orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL REFERENCES customers(id)
    );
    -- orders and products are many-to-many, so we need a middle table
    CREATE TABLE order_items (
        order_id INTEGER REFERENCES orders(id),
        product_id INTEGER REFERENCES products(id),
        qty INTEGER NOT NULL,
        PRIMARY KEY (order_id, product_id)
    );
    INSERT INTO customers VALUES (1, 'Ravi', 'ravi@example.com');
    INSERT INTO products VALUES (1, 'Keyboard', 1200), (2, 'Mouse', 450);
    INSERT INTO orders VALUES (1, 1);
    INSERT INTO order_items VALUES (1, 1, 1), (1, 2, 2);
    """
)

print("Order 1 bill:")
rows = db.execute(
    """
    SELECT c.name, p.name, oi.qty, p.price * oi.qty
    FROM order_items oi
    JOIN orders o    ON o.id = oi.order_id
    JOIN customers c ON c.id = o.customer_id
    JOIN products p  ON p.id = oi.product_id
    """
)
for row in rows:
    print("  ", row)

# The database protects our data: an order for a customer who does not exist is rejected
try:
    db.execute("INSERT INTO orders VALUES (2, 99)")
except sqlite3.IntegrityError as error:
    print("Rejected:", error)
