from app import app


def test_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_missing_date():
    client = app.test_client()

    response = client.post(
        "/predict",
        json={"country": "Germany"}
    )

    assert response.status_code == 400