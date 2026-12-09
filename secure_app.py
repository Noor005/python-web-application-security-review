"""Remediated Flask application used to demonstrate secure coding controls."""

import os
import secrets
import sqlite3
from pathlib import Path

from flask import Flask, render_template_string, request
from werkzeug.security import check_password_hash, generate_password_hash


SEARCH_TEMPLATE = """
<!doctype html>
<title>Secure Search</title>
<h1>Results for {{ query }}</h1>
<ul>
{% for row in rows %}<li>{{ row[0] }}</li>{% endfor %}
</ul>
"""


def initialize_database(database_path):
    """Create demonstration data with a salted password hash."""
    with sqlite3.connect(database_path) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT OR IGNORE INTO users VALUES (?, ?)",
            ("demo", generate_password_hash("LocalDemoPassword!42")),
        )


def create_app(database_path=None):
    """Create and configure the secured application."""
    app = Flask(__name__)
    app.config.update(
        DATABASE=str(database_path or Path(__file__).with_name("secure.db")),
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY", secrets.token_hex(32)),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("FLASK_ENV") == "production",
    )
    initialize_database(app.config["DATABASE"])

    @app.after_request
    def add_security_headers(response):
        response.headers["Content-Security-Policy"] = "default-src 'self'"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response

    @app.get("/")
    def index():
        return '<h1>Secure Training App</h1><a href="/search">Search</a>'

    @app.get("/search")
    def search():
        query = request.args.get("q", "")[:100]
        with sqlite3.connect(app.config["DATABASE"]) as connection:
            rows = connection.execute(
                "SELECT username FROM users WHERE username LIKE ?",
                (f"%{query}%",),
            ).fetchall()
        return render_template_string(SEARCH_TEMPLATE, query=query, rows=rows)

    @app.post("/login")
    def login():
        username = request.form.get("username", "")[:100]
        password = request.form.get("password", "")[:200]
        with sqlite3.connect(app.config["DATABASE"]) as connection:
            user = connection.execute(
                "SELECT username, password_hash FROM users WHERE username = ?",
                (username,),
            ).fetchone()

        if user and check_password_hash(user[1], password):
            return "Login successful", 200
        return "Invalid credentials", 401

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5001, debug=False)

