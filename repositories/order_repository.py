"""SQLite repository for orders and their items.

Orders are returned as dictionaries containing an ``items`` list.
"""

from repositories.database import DATABASE_PATH, get_connection


class OrderRepository:
    def __init__(self, path=DATABASE_PATH):
        self.path = path

    def load(self):
        with get_connection(self.path) as connection:
            orders = connection.execute(
                "SELECT order_id, total, status FROM orders ORDER BY order_id"
            ).fetchall()
            result = []
            for order in orders:
                items = connection.execute(
                    "SELECT code, quantity FROM order_items WHERE order_id = ?",
                    (order["order_id"],),
                ).fetchall()
                result.append(
                    {
                        "order_id": order["order_id"],
                        "total": order["total"],
                        "status": order["status"],
                        "items": [dict(item) for item in items],
                    }
                )
            return result

    def save(self, order):
        """Save an order and all its items in one transaction."""
        with get_connection(self.path) as connection:
            connection.execute(
                "INSERT INTO orders (order_id, total, status) VALUES (?, ?, ?)",
                (order["order_id"], order["total"], order["status"]),
            )
            for item in order["items"]:
                connection.execute(
                    """
                    INSERT INTO order_items (order_id, code, quantity)
                    VALUES (?, ?, ?)
                    """,
                    (order["order_id"], item["code"], item["quantity"]),
                )

    def next_order_id(self):
        with get_connection(self.path) as connection:
            row = connection.execute("SELECT COUNT(*) AS n FROM orders").fetchone()
            return f"ORD-{row['n'] + 1:03d}"
