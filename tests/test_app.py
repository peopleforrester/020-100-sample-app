# ABOUTME: Tests for the Demo 020-100 sample Flask application.
# ABOUTME: Validates index, health, and 404 behavior using the Flask test client.
import pytest

from src.app import create_app


@pytest.fixture()
def client():
    """Create a test client for the Flask application."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_index_returns_ok(client):
    """GET / returns 200 with expected JSON message."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "020-100" in data["message"]


def test_health_returns_healthy(client):
    """GET /health returns 200 with healthy=True."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["healthy"] is True


def test_not_found_returns_404(client):
    """GET on unknown route returns 404."""
    response = client.get("/nonexistent")
    assert response.status_code == 404
