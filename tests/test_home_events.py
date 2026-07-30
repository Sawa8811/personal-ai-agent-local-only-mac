import os

import pytest
from fastapi.testclient import TestClient

from personal_ai_agent.app import create_app
from personal_ai_agent.database import create_database_engine, init_database, reset_database


def postgres_test_url():
    database_url = os.environ.get("TEST_DATABASE_URL")
    if not database_url:
        pytest.skip("TEST_DATABASE_URL is required for PostgreSQL integration tests")
    return database_url


def test_home_event_is_recorded_and_returned():
    engine = create_database_engine(postgres_test_url())
    init_database(engine)
    reset_database(engine)
    client = TestClient(create_app(engine=engine))

    response = client.post(
        "/events/home",
        json={
            "event": "sleep",
            "source": "apple_home_shortcut",
            "metadata": {"room": "bedroom"},
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["event"] == "sleep"
    assert body["source"] == "apple_home_shortcut"
    assert body["metadata"] == {"room": "bedroom"}
    assert body["occurred_at"] is not None

    list_response = client.get("/events/home")

    assert list_response.status_code == 200
    assert list_response.json()["items"] == [body]


def test_home_event_requires_non_empty_event():
    engine = create_database_engine(postgres_test_url())
    init_database(engine)
    reset_database(engine)
    client = TestClient(create_app(engine=engine))

    response = client.post("/events/home", json={"event": "   "})

    assert response.status_code == 422
