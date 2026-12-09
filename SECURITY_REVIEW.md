# Web Application Security Review

## Scope

This assessment reviews a deliberately vulnerable local Flask application. The
review combines manual source-code inspection, focused security regression
tests, Bandit static analysis, and dependency auditing. The application is
educational and must not be deployed or exposed to a network.

## Findings and remediation

| ID | Severity | Finding | Evidence | Remediation |
| --- | --- | --- | --- | --- |
| WEB-01 | High | SQL injection in search and authentication | User-controlled values were inserted into SQL with f-strings. | Replaced dynamic SQL with parameterized queries and added a login-bypass regression test. |
| WEB-02 | High | Reflected cross-site scripting | The search term was returned through `Markup`, disabling output encoding. | Restored Jinja autoescaping, limited input length, added a CSP, and tested that script tags are encoded. |
| WEB-03 | High | Plaintext credential storage | The demonstration password was stored and compared as plaintext. | Replaced it with Werkzeug salted password hashing and constant-time verification. |
| WEB-04 | Medium | Missing browser security headers | Responses omitted CSP, clickjacking, MIME-sniffing, and referrer protections. | Added CSP, `X-Frame-Options`, `X-Content-Type-Options`, and `Referrer-Policy` headers. |
| WEB-05 | Medium | Hard-coded secret and unsafe debug mode | A fixed Flask secret and debug mode appeared in the vulnerable version. | Generate a high-entropy development secret, support an environment-provided production secret, and disable debug mode. |

## Validation

- `pytest` verifies security headers, XSS encoding, SQL-injection resistance,
  and hashed-password authentication.
- `bandit` performs static security analysis against the remediated Python app.
- `pip-audit` checks the dependency manifest for known vulnerabilities.
- GitHub Actions executes these controls for every push and pull request.

## Residual risk and next steps

This lab demonstrates focused remediations and is not a production-ready
authentication service. Future work would add CSRF protection, rate limiting,
centralized audit logging, secrets management, authenticated sessions, and a
dynamic scan using OWASP ZAP against a disposable test environment.

