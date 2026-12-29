# Topic: 1.3.2 PostgreSQL
# Setup once: uv add "psycopg[binary]"  and start the database (see docker-compose.yml)
# Run: uv run stage-01/1.3.2-postgresql/pg_orders.py
# Use case: save orders safely. If one step fails, nothing is saved (transaction).
import psycopg

DB_URL = "postgresql://lab:lab123@localhost:5432/shop"  # real apps read this from .env


def main() -> None:
    with psycopg.connect(DB_URL) as conn:  # connection closes by itself at the end
        conn.execute("DROP TABLE IF EXISTS orders")
        conn.execute("CREATE TABLE orders (id SERIAL PRIMARY KEY, item TEXT, amount INT CHECK (amount > 0))")
        conn.commit()

        # Transaction: both inserts are saved together, or none is saved
        try:
            conn.execute("INSERT INTO orders (item, amount) VALUES (%s, %s)", ("Keyboard", 1200))
            conn.execute("INSERT INTO orders (item, amount) VALUES (%s, %s)", ("Bad order", -5))  # fails
            conn.commit()
        except psycopg.errors.CheckViolation:
            conn.rollback()  # undo the Keyboard insert also
            print("Rolled back: amount must be more than 0")

        conn.execute("INSERT INTO orders (item, amount) VALUES (%s, %s)", ("Mouse", 450))
        conn.commit()

        rows = conn.execute("SELECT id, item, amount FROM orders").fetchall()
        print("Saved rows:", rows)


if __name__ == "__main__":
    main()
