def test_roadmap_requires_auth(client):
    resp = client.post("/placement/roadmap", json={"target_role": "Backend Developer"})
    assert resp.status_code == 401


def test_roadmap_rejects_empty_role(client, auth_headers):
    resp = client.post("/placement/roadmap", headers=auth_headers, json={"target_role": ""})
    assert resp.status_code == 400


def test_roadmap_fails_gracefully_without_api_key(client, auth_headers):
    resp = client.post(
        "/placement/roadmap", headers=auth_headers, json={"target_role": "Backend Developer"}
    )
    assert resp.status_code == 502
    assert "GEMINI_API_KEY" in resp.json()["detail"]

    health = client.get("/health")
    assert health.status_code == 200


def test_roadmap_history_empty_state(client, auth_headers):
    resp = client.get("/placement/roadmap/history", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json() == []


def test_interview_start_requires_auth(client):
    resp = client.post("/placement/interview/start", json={"target_role": "Backend Developer"})
    assert resp.status_code == 401


def test_interview_start_rejects_empty_role(client, auth_headers):
    resp = client.post(
        "/placement/interview/start", headers=auth_headers, json={"target_role": ""}
    )
    assert resp.status_code == 400


def test_interview_start_fails_gracefully_without_api_key(client, auth_headers):
    resp = client.post(
        "/placement/interview/start",
        headers=auth_headers,
        json={"target_role": "Backend Developer"},
    )
    assert resp.status_code == 502
    assert "GEMINI_API_KEY" in resp.json()["detail"]

    health = client.get("/health")
    assert health.status_code == 200


def test_failed_interview_start_leaves_no_phantom_session(client, auth_headers):
    """
    Regression test: a session used to be committed to the database
    BEFORE the AI call was attempted, so a failed start (e.g. missing API
    key) left a permanently in_progress, zero-message session behind.
    Confirmed and fixed during development -- this pins the fix.
    """
    resp = client.post(
        "/placement/interview/start",
        headers=auth_headers,
        json={"target_role": "Backend Developer"},
    )
    assert resp.status_code == 502  # expected failure, no API key configured

    history = client.get("/placement/interview/history/list", headers=auth_headers)
    assert history.status_code == 200
    assert history.json() == [], "a failed interview start must not leave a phantom session"


def test_respond_to_nonexistent_session(client, auth_headers):
    resp = client.post(
        "/placement/interview/99999/respond",
        headers=auth_headers,
        json={"answer": "Some answer"},
    )
    assert resp.status_code == 404


def test_transcript_for_nonexistent_session(client, auth_headers):
    resp = client.get("/placement/interview/99999", headers=auth_headers)
    assert resp.status_code == 404


def test_interview_history_empty_state(client, auth_headers):
    resp = client.get("/placement/interview/history/list", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json() == []


def test_respond_requires_nonempty_answer(client, auth_headers, monkeypatch):
    """
    Validates the empty-answer rejection without needing a live API call:
    patches the interview service so a session can actually be created,
    then confirms an empty answer is rejected before any AI call happens.
    """
    import app.routers.placement as placement_module

    monkeypatch.setattr(
        placement_module, "start_interview_service", lambda target_role: "First question?"
    )

    start_resp = client.post(
        "/placement/interview/start",
        headers=auth_headers,
        json={"target_role": "Backend Developer"},
    )
    assert start_resp.status_code == 200
    session_id = start_resp.json()["session"]["id"]

    resp = client.post(
        f"/placement/interview/{session_id}/respond",
        headers=auth_headers,
        json={"answer": ""},
    )
    assert resp.status_code == 400
