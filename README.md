# 💸 SpendWise

A personal expense tracker with a full CI/CD pipeline, built by a team of 5 for our DevOps assessment.

Add expenses, see spending by category, set a monthly budget, and watch every change get
tested, scanned, packaged and deployed automatically.

## Tech stack
| Area | Tool |
|---|---|
| App | Python, Flask |
| UI | HTML, CSS, JavaScript, Chart.js |
| Tests | pytest + coverage |
| Code quality | SonarQube |
| Packaging | Docker |
| CI/CD | Jenkins |
| Version control | Git + GitHub |

## Architecture
```mermaid
flowchart LR
    Dev[Developer] -->|git push + PR| GH[GitHub]
    GH -->|poll every 2 min| J[Jenkins]
    J --> T[Run tests]
    T --> S[SonarQube scan]
    S --> Q{Quality Gate}
    Q -->|pass| B[Docker build]
    B --> D[Deploy container]
    D --> U[SpendWise on :5000]
```

## API
| Method | Endpoint | What it does |
|---|---|---|
| GET | /health | App status + build number |
| POST | /expenses | Add an expense |
| GET | /expenses | List expenses |
| GET | /expenses/&lt;id&gt; | View one expense |
| DELETE | /expenses/&lt;id&gt; | Delete an expense |
| GET | /summary | Totals by category |
| GET / PUT | /budget | View / set monthly budget |

## Run it locally
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest -v
python app.py                   # open http://localhost:5000
```

## Docs
- [Infrastructure setup (Jenkins + SonarQube)](docs/setup.md)
- [Docker](docs/docker.md)
- [Jenkins pipeline](docs/pipeline.md)
- [SonarQube](docs/sonarqube.md)

## Team
| Member | Feature | DevOps |
|---|---|---|
| Mahathi | Skeleton + Add expense | Repo setup + README |
| Madhukeshwar | List / view / delete | Dockerfile |
| Manish | Summary | Jenkinsfile |
| Likhith | Budget | SonarQube |
| Jeevan | Dashboard UI | Jenkins + SonarQube in Docker |