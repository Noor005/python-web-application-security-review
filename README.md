# Python Web Application Security Review

A portfolio lab demonstrating manual secure-code review, vulnerability
remediation, automated security testing, and CI security gates for a Python
Flask application.

> **Safety notice:** `vulnerable_app.py` is intentionally insecure. Run it only
> on `127.0.0.1` in a local training environment. Never deploy it or expose it
> to a network.

## What the review found

- SQL injection in search and login queries
- Reflected cross-site scripting (XSS)
- Plaintext password storage
- A hard-coded application secret and debug mode
- Missing browser security headers

The secured implementation uses parameterized SQL, Jinja output encoding,
salted password hashing, safer secret handling, input limits, security headers,
and automated regression tests. See [SECURITY_REVIEW.md](SECURITY_REVIEW.md) for
the assessment report.

## Project structure

```text
.
├── vulnerable_app.py          # Deliberately insecure training target
├── secure_app.py              # Remediated implementation
├── tests/test_security.py     # Security regression tests
├── SECURITY_REVIEW.md         # Findings, severity, evidence, remediation
└── .github/workflows/security.yml
```

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -v
bandit -q secure_app.py
pip-audit -r requirements.txt
python secure_app.py
```

Open `http://127.0.0.1:5001`. The intentionally vulnerable version can be run
separately with `python vulnerable_app.py` and listens only on localhost.

## Security controls validated

| Control | Implementation | Automated evidence |
| --- | --- | --- |
| Injection prevention | Parameterized SQLite queries | SQL-injection login test |
| XSS prevention | Jinja autoescaping and CSP | Reflected-XSS encoding test |
| Credential protection | Werkzeug salted password hashing | Valid/invalid login tests |
| Browser hardening | CSP, frame, MIME, and referrer headers | Header regression test |
| CI security gates | Pytest, Bandit, and pip-audit | GitHub Actions workflow |

## Resume summary

**Python Web Application Security Review** — Tested an intentionally vulnerable
Flask application for SQL injection, cross-site scripting, insecure credential
handling, and missing security headers. Remediated the Python code and added
automated security tests through GitHub Actions.

