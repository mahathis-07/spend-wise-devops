from flask import Blueprint, jsonify

import store

bp = Blueprint("summary", __name__)


@bp.route("/summary", methods=["GET"])
def summary():
    by_category = {}
    for expense in store.expenses:
        category = expense["category"]
        by_category[category] = round(by_category.get(category, 0) + expense["amount"], 2)

    total = round(sum(expense["amount"] for expense in store.expenses), 2)
    return jsonify(total=total, count=len(store.expenses), by_category=by_category)
