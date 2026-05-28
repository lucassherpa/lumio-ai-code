"""HTTP layer only: parse request, call a service, shape the response."""
from flask import Blueprint, jsonify, request

from src.services.product_service import get_product, list_products
from src.connectors.db import get_connection

bp = Blueprint("products", __name__)


@bp.route("/products")
def products():
    return jsonify(list_products())


@bp.route("/product")
def product():
    result = get_product(request.args.get("id"))
    if result is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(result)


@bp.route("/product-by-name")
def product_by_name():
    name = request.args.get("name")
    if not name:
        return jsonify({"error": "name parameter required"}), 400

    conn = get_connection()
    row = conn.execute(
        "SELECT id, name, price_cents FROM products WHERE name = ?", (name,)
    ).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "not found"}), 404

    return jsonify({"id": row["id"], "name": row["name"], "price_cents": row["price_cents"]})
