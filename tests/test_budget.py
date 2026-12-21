def test_budget_not_set_at_start(client):
    assert client.get("/budget").get_json()["status"] == "not set"


def test_set_budget(client):
    response = client.put("/budget", json={"limit": 1000})
    assert response.status_code == 200
    assert response.get_json()["limit"] == 1000


def test_set_budget_rejects_bad_value(client):
    assert client.put("/budget", json={"limit": -100}).status_code == 400


def test_budget_ok(client):
    client.put("/budget", json={"limit": 1000})
    client.post("/expenses", json={"title": "Books", "amount": 300})
    data = client.get("/budget").get_json()
    assert data["spent"] == 300
    assert data["remaining"] == 700
    assert data["percent_used"] == 30
    assert data["status"] == "ok"


def test_budget_warning(client):
    client.put("/budget", json={"limit": 1000})
    client.post("/expenses", json={"title": "Phone", "amount": 850})
    assert client.get("/budget").get_json()["status"] == "warning"


def test_budget_over(client):
    client.put("/budget", json={"limit": 1000})
    client.post("/expenses", json={"title": "Trip", "amount": 1200})
    data = client.get("/budget").get_json()
    assert data["status"] == "over"
    assert data["remaining"] == -200
