from flask import Blueprint, jsonify

import store

bp = Blueprint("view", __name__)


def find_expense(expense_id):
    return next((expense for expense in store.expenses if expense["id"] == expense_id), None)


@bp.route("/expenses", methods=["GET"])
def list_expenses():
    return jsonify(store.expenses)


@bp.route("/expenses/<int:expense_id>", methods=["GET"])
def get_expense(expense_id):
    expense = find_expense(expense_id)
    if expense is None:
        return jsonify(error="expense not found"), 404
    return jsonify(expense)


@bp.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expense = find_expense(expense_id)
    if expense is None:
        return jsonify(error="expense not found"), 404
    store.expenses.remove(expense)
    return "", 204
