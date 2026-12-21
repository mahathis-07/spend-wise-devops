from flask import Blueprint, jsonify, request

import store

bp = Blueprint("budget", __name__)


def budget_status(percent_used, limit):
    if limit == 0:
        return "not set"
    if percent_used > 100:
        return "over"
    if percent_used >= 80:
        return "warning"
    return "ok"


@bp.route("/budget", methods=["GET"])
def get_budget():
    limit = store.budget["limit"]
    spent = round(sum(expense["amount"] for expense in store.expenses), 2)
    percent_used = round(spent / limit * 100, 1) if limit else 0
    return jsonify(
        limit=limit,
        spent=spent,
        remaining=round(limit - spent, 2),
        percent_used=percent_used,
        status=budget_status(percent_used, limit),
    )


@bp.route("/budget", methods=["PUT"])
def set_budget():
    data = request.get_json(silent=True) or {}
    limit = data.get("limit")
    valid = isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0
    if not valid:
        return jsonify(error="limit must be a positive number"), 400
    store.budget["limit"] = round(float(limit), 2)
    return get_budget()
