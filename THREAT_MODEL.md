# Threat Model

## 1. Purpose and scope

This threat model evaluates the local Flask training application and its secure implementation. The assessment focuses on the browser, Flask routes, SQLite database, application configuration, source repository, and CI security controls.

The application is an educational lab and is not intended for production deployment.

## 2. Security objectives

- Prevent unauthorized authentication.
- Protect credentials from disclosure.
- Prevent untrusted input from changing database queries.
- Prevent untrusted content from executing in a user’s browser.
- Protect application secrets and configuration.
- Detect security regressions before code is merged.

## 3. Assets

| Asset | Security requirement |
| --- | --- |
| User credentials | Confidentiality and integrity |
| Authentication process | Integrity and availability |
| SQLite data | Confidentiality and integrity |
| Flask application secret | Confidentiality |
| Source code | Integrity |
| GitHub Actions workflow | Integrity and availability |
| Security findings and test results | Integrity |

## 4. Architecture and data flow

```mermaid
flowchart LR
    U["User browser"] -->|"HTTP requests"| A["Flask application"]
    A -->|"Parameterized SQL"| D[("SQLite database")]
    A -->|"Encoded HTML and security headers"| U
    R["GitHub repository"] -->|"Push or pull request"| C["GitHub Actions"]
    C -->|"Pytest, Bandit, pip-audit"| R
```

## 5. Trust boundaries

1. **Browser-to-application boundary:** User-controlled HTTP input enters the Flask application.
2. **Application-to-database boundary:** The application sends queries to SQLite.
3. **Repository-to-CI boundary:** Committed code triggers automated security checks.
4. **Environment-to-application boundary:** Environment variables provide production secrets and configuration.

## 6. Entry points

- `GET /search`
- `POST /login`
- Form fields and query-string parameters
- Environment variables
- Python dependencies
- Repository changes and pull requests

## 7. STRIDE threat analysis

| ID | STRIDE category | Threat | Impact | Risk | Mitigation |
| --- | --- | --- | --- | --- | --- |
| TM-01 | Spoofing / Elevation of privilege | SQL injection bypasses authentication | Unauthorized access | High | Parameterized queries and login-bypass regression tests |
| TM-02 | Tampering / Information disclosure | Reflected XSS executes attacker-controlled JavaScript | Session or data exposure | High | Jinja autoescaping, input limits, CSP, and XSS regression tests |
| TM-03 | Information disclosure | Plaintext passwords expose credentials if the database is accessed | Credential compromise | High | Salted password hashing and secure password verification |
| TM-04 | Information disclosure | A hard-coded application secret exposes session-signing material | Session manipulation | Medium | High-entropy secret generation and environment-provided production secrets |
| TM-05 | Tampering / Elevation of privilege | Debug mode exposes internal application details | Increased attack capability | Medium | Debug mode disabled in the secured implementation |
| TM-06 | Denial of service | Repeated or oversized requests consume application resources | Reduced availability | Medium | Input-length limits; production deployment would require rate limiting |
| TM-07 | Repudiation | Limited audit logging makes malicious activity difficult to investigate | Weak forensic evidence | Medium | Future centralized security logging and authentication-event monitoring |
| TM-08 | Tampering | Vulnerable dependencies or unsafe code changes enter the repository | Application compromise | High | Pytest, Bandit, pip-audit, and GitHub Actions security gates |

## 8. Security validation

- SQL-injection payloads cannot bypass authentication.
- XSS payloads are encoded before being returned to the browser.
- Passwords are stored as salted hashes.
- Security headers are added to application responses.
- Bandit scans the remediated Python source.
- pip-audit checks dependencies for known vulnerabilities.
- GitHub Actions runs security checks on pushes and pull requests.
- OWASP ZAP performs a baseline dynamic scan against the secured application.

## 9. Residual risk

The secured application is a focused training lab rather than a production authentication service. Remaining production concerns include CSRF protection, rate limiting, centralized logging, secure session management, secrets management, TLS termination, database authorization, and continuous dynamic application security testing.
