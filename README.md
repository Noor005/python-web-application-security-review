# Python Web Application Security Review

[![Application Security Checks](https://github.com/Noor005/python-web-application-security-review/actions/workflows/security.yml/badge.svg)](https://github.com/Noor005/python-web-application-security-review/actions/workflows/security.yml)
[![OWASP ZAP Baseline Scan](https://github.com/Noor005/python-web-application-security-review/actions/workflows/zap-baseline.yml/badge.svg)](https://github.com/Noor005/python-web-application-security-review/actions/workflows/zap-baseline.yml)

An end-to-end application security review of an intentionally vulnerable Python
Flask application. The project identifies and remediates common web
vulnerabilities, documents risk using OWASP, CWE, and STRIDE, and verifies the
fixes through automated security testing in GitHub Actions.

> **Safety notice:** `vulnerable_app.py` is intentionally insecure. Run it only
> on `127.0.0.1` in a local training environment. Never deploy it or expose it
> to a network.

## Project objective

Demonstrate a practical AppSec workflow: inspect source code, reproduce
security issues, assess their risk, implement secure-code fixes, and add
automated checks that detect regressions before changes are merged.

## Security findings and remediation

| Finding | Risk | Remediation | Mapping |
| --- | --- | --- | --- |
| SQL injection in search and authentication | Authentication bypass and unauthorized database access | Parameterized SQLite queries and a login-bypass regression test | OWASP A03, CWE-89 |
| Reflected cross-site scripting | Attacker-controlled JavaScript execution in the browser | Jinja autoescaping, input limits, CSP, and an encoding regression test | OWASP A03, CWE-79 |
| Plaintext password storage | Credential disclosure and reuse | Salted Werkzeug password hashing and secure verification | OWASP A02, CWE-256 |
| Missing browser security headers | Increased exposure to injection, framing, and MIME-sniffing attacks | CSP, `X-Frame-Options`, `X-Content-Type-Options`, and `Referrer-Policy` | OWASP A05, CWE-693 |
| Hard-coded secret and debug mode | Secret exposure and disclosure of application internals | Environment-supported secret handling and debug mode disabled | OWASP A02/A05, CWE-798/CWE-489 |

The complete assessment, severity ratings, and residual risks are documented in
[SECURITY_REVIEW.md](SECURITY_REVIEW.md).

## Skills demonstrated

- Manual secure-code review and vulnerability remediation
- SQL injection and reflected XSS testing
- Secure password storage and application configuration
- OWASP Top 10 and CWE vulnerability mapping
- STRIDE threat modeling, trust boundaries, and data-flow analysis
- Python security regression testing with Pytest
- Static analysis with Bandit and dependency auditing with pip-audit
- Dynamic application security testing with OWASP ZAP
- CI security automation with GitHub Actions

## Automated security validation

| Control | Implementation | Automated evidence |
| --- | --- | --- |
| Injection prevention | Parameterized SQLite queries | SQL-injection login test |
| XSS prevention | Jinja autoescaping, input limits, and CSP | Reflected-XSS encoding test |
| Credential protection | Salted password hashing | Valid and invalid login tests |
| Browser hardening | CSP, frame, MIME, and referrer headers | Header regression test |
| Static and dependency analysis | Bandit and pip-audit | GitHub Actions workflow |
| Dynamic security testing | OWASP ZAP baseline scan against the secured app | ZAP workflow and report artifact |

### Security regression tests

![Four Pytest security regression tests passing](docs/images/security-tests-passing.png)

### GitHub Actions security checks

![Application Security Checks workflow passing in GitHub Actions](docs/images/github-actions-passing.png)

## Threat model

The [STRIDE threat model](THREAT_MODEL.md) documents security objectives,
assets, trust boundaries, entry points, abuse cases, mitigations, validation,
and residual risk. It includes a Mermaid data-flow diagram covering the browser,
Flask application, SQLite database, source repository, and CI pipeline.

## Project structure

```text
.
├── vulnerable_app.py                  # Deliberately insecure training target
├── secure_app.py                      # Remediated Flask implementation
├── tests/test_security.py             # Security regression tests
├── SECURITY_REVIEW.md                 # Findings, OWASP/CWE mappings, remediation
├── THREAT_MODEL.md                    # STRIDE analysis and data-flow diagram
├── docs/images/                       # Validation screenshots
└── .github/workflows/
    ├── security.yml                   # Pytest, Bandit, and pip-audit
    └── zap-baseline.yml               # OWASP ZAP dynamic scan
```

## Run the secured application locally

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
