import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import app.database as database_module
import app.main as main_module
from app.main import app
from app.database import Base, get_db


@pytest.fixture()
def client(monkeypatch):
    # Fresh in-memory SQLite per test -- fully isolated from the real dev
    # database and from other tests. StaticPool is required: plain
    # sqlite:///:memory: gives each new connection its own separate
    # database, so without a shared pool the tables created here would be
    # invisible to the connection the app actually uses per-request.
    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

    # main.py's lifespan handler calls Base.metadata.create_all(bind=engine)
    # using the module-level `engine` from app.database directly -- NOT
    # through the get_db dependency, so overriding get_db alone doesn't
    # reach it. Patch the module-level engine itself so the lifespan
    # handler (which really does run, since TestClient's context manager
    # triggers it) creates tables in the test database instead of the
    # real configured one.
    monkeypatch.setattr(database_module, "engine", test_engine)
    monkeypatch.setattr(main_module, "engine", test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture()
def auth_token(client):
    """Registers a fresh user and returns a valid JWT for it."""
    resp = client.post(
        "/auth/register",
        json={"email": "test@example.com", "password": "testpass123"},
    )
    assert resp.status_code == 201
    return resp.json()["access_token"]


@pytest.fixture()
def auth_headers(auth_token):
    return {"Authorization": f"Bearer {auth_token}"}
