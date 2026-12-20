"""In-memory storage shared by all features."""

expenses = []
budget = {"limit": 0}
_next_id = 1


def add(title, amount, category):
    global _next_id
    item = {"id": _next_id, "title": title, "amount": round(float(amount), 2), "category": category}
    expenses.append(item)
    _next_id += 1
    return item


def reset():
    global _next_id
    expenses.clear()
    budget["limit"] = 0
    _next_id = 1