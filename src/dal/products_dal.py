"""Data access: SQL lives here, parameterized."""
from src.connectors.db import get_connection


def all_products():
    conn = get_connection()
    rows = conn.execute("SELECT id, name, price_cents FROM products").fetchall()
    conn.close()
    return rows


def product_by_id(product_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT id, name, price_cents FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    conn.close()
    return row
