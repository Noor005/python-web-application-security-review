"""Security regression tests for the remediated Flask application."""

import pytest

from secure_app import create_app


@pytest.fixture()
def client(tmp_path):
    app = create_app(tmp_path / "test.db")
    app.config.update(TESTING=True)
    return app.test_client()


def test_security_headers_are_present(client):
    response = client.get("/")
    assert response.headers["Content-Security-Policy"] == "default-src 'self'"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "no-referrer"


def test_reflected_xss_payload_is_encoded(client):
    payload = "<script>alert('xss')</script>"
    response = client.get("/search", query_string={"q": payload})
    page = response.get_data(as_text=True)
    assert payload not in page
    assert "&lt;script&gt;" in page


def test_sql_injection_cannot_bypass_login(client):
    response = client.post(
        "/login",
        data={"username": "' OR 1=1 --", "password": "anything"},
    )
    assert response.status_code == 401


def test_valid_password_hash_authenticates(client):
    response = client.post(
        "/login",
        data={"username": "demo", "password": "LocalDemoPassword!42"},
    )
    assert response.status_code == 200

