# Jenkins pipeline

Jenkins checks GitHub every 2 minutes (Poll SCM). When `main` changes, it runs the
`Jenkinsfile` from top to bottom. If any stage fails, the pipeline stops and nothing
broken gets deployed.

| Stage | What it does | Why |
|---|---|---|
| Checkout | Downloads the latest code from GitHub | Builds exactly what is in the repo |
| Install & Test | Creates a Python venv, installs libraries, runs pytest with coverage | Catches bugs before deploy |
| SonarQube Analysis | Sends code + coverage to SonarQube | Finds bugs, code smells, security issues |
| Quality Gate | Waits for SonarQube's pass/fail | Blocks low-quality code automatically |
| Docker Build | Builds the image tagged with the build number, e.g. `spendwise:12` | Every version is packaged and traceable |
| Deploy | Replaces the old container with the new one on port 5000 | New version goes live |
| Smoke Test | Calls `/health` inside the new container | Proves the deployment works |

## Useful words
- **Build number** (`$BUILD_NUMBER`): Jenkins counts every run. We pass it to the app as
  `APP_VERSION`, so the dashboard shows "Build #12 • deployed by Jenkins".
- **post / always**: runs even if the stage fails, so test results are always saved.
- **junit**: shows the test results as a graph in Jenkins.
- **Poll SCM `H/2 * * * *`**: check GitHub for changes every 2 minutes.
  We poll because GitHub cannot reach Jenkins on a laptop.

## Where to look in Jenkins
- **Stage View**: one box per stage; green = passed, red = failed.
- **Console Output**: the full log of every command.
- **Test Result**: which tests ran and passed.
