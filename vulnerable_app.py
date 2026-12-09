"""Intentionally vulnerable Flask application for local security training only.

Never deploy or expose this application to a network.
"""

import sqlite3
from pathlib import Path

from flask import Flask, request
from markupsafe import Markup


DATABASE = Path(__file__).with_name("vulnerable.db")
app = Flask(__name__)
app.config["SECRET_KEY"] = "development-secret"


def initialize_database():
    """Create intentionally insecure demonstration data."""
    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(username TEXT PRIMARY KEY, password TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT OR IGNORE INTO users VALUES ('demo', 'Password123')"
        )


@app.get("/")
def index():
    return '<h1>Vulnerable Training App</h1><a href="/search">Search</a>'


@app.get("/search")
def search():
    query = request.args.get("q", "")
    with sqlite3.connect(DATABASE) as connection:
        # VULNERABLE: untrusted input is concatenated into a SQL statement.
        rows = connection.execute(
            f"SELECT username FROM users WHERE username LIKE '%{query}%'"
        ).fetchall()

    # VULNERABLE: Markup disables output encoding for untrusted input.
    return Markup(f"<h1>Results for {query}</h1><p>{rows}</p>")


@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    with sqlite3.connect(DATABASE) as connection:
        # VULNERABLE: SQL injection and plaintext password comparison.
        statement = (
            "SELECT username FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )
        user = connection.execute(statement).fetchone()
    return ("Login successful", 200) if user else ("Invalid credentials", 401)


if __name__ == "__main__":
    initialize_database()
    app.run(host="127.0.0.1", port=5000, debug=True)

