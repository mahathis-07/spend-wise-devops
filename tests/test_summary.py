
def test_summary_when_empty(client):
    assert client.get("/summary").get_json() == {"total": 0, "count": 0, "by_category": {}}


def test_summary_totals(client):
    client.post("/expenses", json={"title": "Tea", "amount": 20, "category": "food"})
    client.post("/expenses", json={"title": "Rice", "amount": 80, "category": "food"})
    client.post("/expenses", json={"title": "Auto", "amount": 50, "category": "travel"})

    data = client.get("/summary").get_json()
    assert data["total"] == 150
    assert data["count"] == 3
    assert data["by_category"] == {"food": 100, "travel": 50}
