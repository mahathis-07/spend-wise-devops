# SonarQube

SonarQube reads our code and reports problems before they reach users.

## What it checks

| Item | Meaning |
|---|---|
| Bugs | Code that is likely to break |
| Vulnerabilities | Security problems |
| Code smells | Messy code that is hard to maintain |
| Coverage | % of our code that the tests actually run |
| Duplications | Copy-pasted code |

## Quality Gate

A list of pass/fail rules (default: "Sonar way"), e.g. new code must have
no new bugs and at least 80% coverage. If the gate fails,
`waitForQualityGate abortPipeline: true` stops the pipeline, so the app is
NOT built or deployed.

## How it connects to Jenkins

1. pytest writes `coverage.xml` and `test-results.xml`.
2. `sonar-scanner` reads `sonar-project.properties`, then sends code and
   reports to SonarQube.
3. When SonarQube finishes, it calls Jenkins back through a **webhook**
   (`http://jenkins:8080/sonarqube-webhook/`) with the gate result.
4. The Quality Gate stage turns green or red.

## sonar-project.properties

| Setting | Meaning |
|---|---|
| `projectKey` | Unique ID of the project |
| `sources=.` + `exclusions` | Scan app code, skip venv, tests, UI files, and docs |
| `tests=tests` | Where the tests are |
| `coverage.reportPaths` | Coverage file created by pytest-cov |

Open http://localhost:9000 → Projects → SpendWise to see the report.
