from flask import Blueprint, jsonify, request

import store

bp = Blueprint("add", __name__)


@bp.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    amount = data.get("amount")
    category = str(data.get("category") or "general").strip().lower()

    valid_amount = isinstance(amount, (int, float)) and not isinstance(amount, bool) and amount > 0
    if not title or not valid_amount:
        return jsonify(error="title and a positive amount are required"), 400

    return jsonify(store.add(title, amount, category)), 201