def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"SpendWise" in response.data


def test_static_files_are_served(client):
    assert client.get("/static/style.css").status_code == 200
    assert client.get("/static/app.js").status_code == 200
