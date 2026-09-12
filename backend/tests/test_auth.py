def test_register(client):
    resp = client.post(
        "/auth/register", json={"email": "new@example.com", "password": "testpass123"}
    )
    assert resp.status_code == 201
    body = resp.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"


def test_duplicate_registration_rejected(client):
    client.post("/auth/register", json={"email": "dup@example.com", "password": "testpass123"})
    resp = client.post(
        "/auth/register", json={"email": "dup@example.com", "password": "testpass123"}
    )
    assert resp.status_code == 400


def test_login_success(client):
    client.post("/auth/register", json={"email": "login@example.com", "password": "testpass123"})
    resp = client.post(
        "/auth/login", data={"username": "login@example.com", "password": "testpass123"}
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_wrong_password_rejected(client):
    client.post("/auth/register", json={"email": "wp@example.com", "password": "testpass123"})
    resp = client.post(
        "/auth/login", data={"username": "wp@example.com", "password": "wrongpassword"}
    )
    assert resp.status_code == 401


def test_login_nonexistent_user_rejected(client):
    resp = client.post(
        "/auth/login", data={"username": "nobody@example.com", "password": "whatever"}
    )
    assert resp.status_code == 401


def test_protected_route_requires_auth(client):
    resp = client.get("/resume/analytics")
    assert resp.status_code == 401


def test_protected_route_with_valid_token(client, auth_headers):
    resp = client.get("/resume/analytics", headers=auth_headers)
    assert resp.status_code == 200
