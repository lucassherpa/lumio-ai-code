"""Orchestration only. No SQL, no HTTP."""
from src.dal import products_dal


def list_products():
    return [_shape(r) for r in products_dal.all_products()]


def get_product(product_id):
    row = products_dal.product_by_id(product_id)
    return _shape(row) if row else None


def _shape(row):
    return {"id": row["id"], "name": row["name"], "price_cents": row["price_cents"]}
