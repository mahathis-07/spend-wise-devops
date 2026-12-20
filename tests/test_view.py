def test_list_is_empty_at_start(client):
    assert client.get("/expenses").get_json() == []


def test_list_and_get_one(client):
    client.post("/expenses", json={"title": "Bus", "amount": 30, "category": "travel"})
    assert len(client.get("/expenses").get_json()) == 1
    assert client.get("/expenses/1").get_json()["title"] == "Bus"


def test_get_missing_returns_404(client):
    assert client.get("/expenses/99").status_code == 404


def test_delete(client):
    client.post("/expenses", json={"title": "Pen", "amount": 10})
    assert client.delete("/expenses/1").status_code == 204
    assert client.get("/expenses/1").status_code == 404


def test_delete_missing_returns_404(client):
    assert client.delete("/expenses/99").status_code == 404
