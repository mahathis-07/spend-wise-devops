def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_expense(client):
    response = client.post("/expenses", json={"title": "Lunch", "amount": 120, "category": "Food"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] == 1
    assert data["category"] == "food"


def test_add_uses_general_category_by_default(client):
    response = client.post("/expenses", json={"title": "Pen", "amount": 10})
    assert response.get_json()["category"] == "general"


def test_add_rejects_missing_title(client):
    assert client.post("/expenses", json={"amount": 50}).status_code == 400


def test_add_rejects_negative_amount(client):
    assert client.post("/expenses", json={"title": "Bad", "amount": -5}).status_code == 400
    