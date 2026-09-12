def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_register_and_login(client):
    resp = client.post(
        "/auth/register", json={"email": "smoke@example.com", "password": "testpass123"}
    )
    assert resp.status_code == 201
    assert "access_token" in resp.json()

    resp = client.post(
        "/auth/login",
        data={"username": "smoke@example.com", "password": "testpass123"},
    )
    assert resp.status_code == 200
