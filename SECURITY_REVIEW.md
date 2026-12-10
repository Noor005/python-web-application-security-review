# Web Application Security Review

## Scope

This assessment reviews a deliberately vulnerable local Flask application. The
review combines manual source-code inspection, focused security regression
tests, Bandit static analysis, and dependency auditing. The application is
educational and must not be deployed or exposed to a network.

## Findings and remediation

| ID | Severity | OWASP Top 10 | CWE | Finding | Remediation |
| --- | --- | --- | --- | --- | --- |
| WEB-01 | High | A03:2021 – Injection | CWE-89 | SQL injection in search and authentication queries | Replaced dynamically constructed SQL with parameterized queries and added an authentication-bypass regression test. |
| WEB-02 | High | A03:2021 – Injection | CWE-79 | Reflected cross-site scripting caused by unencoded user input | Restored Jinja autoescaping, limited input length, added a Content Security Policy, and tested that script tags are encoded. |
| WEB-03 | High | A02:2021 – Cryptographic Failures | CWE-256 | Plaintext password storage and comparison | Replaced plaintext credentials with salted Werkzeug password hashing and secure verification. |
| WEB-04 | Medium | A05:2021 – Security Misconfiguration | CWE-693 | Missing browser security headers | Added CSP, X-Frame-Options, X-Content-Type-Options, and Referrer-Policy headers. |
| WEB-05 | Medium | A02/A05:2021 – Cryptographic Failures and Security Misconfiguration | CWE-798 / CWE-489 | Hard-coded application secret and active debug mode | Replaced the fixed secret with a high-entropy value, supported an environment-provided production secret, and disabled debug mode. |
## Validation

- `pytest` verifies security headers, XSS encoding, SQL-injection resistance,
  and hashed-password authentication.
- `bandit` performs static security analysis against the remediated Python app.
- `pip-audit` checks the dependency manifest for known vulnerabilities.
- GitHub Actions executes these controls for every push and pull request.
- OWASP ZAP performs a baseline dynamic scan against the secured application and
  uploads the report as a workflow artifact.

## Residual risk and next steps

This lab demonstrates focused remediations and is not a production-ready
authentication service. Future work would add CSRF protection, rate limiting,
centralized audit logging, secrets management, authenticated sessions, and a
tuned authenticated DAST policy for a disposable test environment.

