# Setup: Jenkins + SonarQube (Mac and Windows)

Both tools run in Docker, so the steps are the same on every laptop.
Docker Desktop must be running, with at least 4 GB memory.

## 1. Start them
```bash
cd devops
docker compose up -d --build
```
The first run downloads a lot, so it can take a while. Check with `docker ps`:
you should see `jenkins` and `sonarqube`.

## 2. Set up SonarQube (http://localhost:9000)
1. Log in with `admin` / `admin`, then set a new password.
2. Avatar (top right) > **My Account** > **Security** > Generate Token:
   name `jenkins`, type **Global Analysis Token** > **Generate**. Copy it.
3. **Administration** > **Configuration** > **Webhooks** > **Create**:
   name `jenkins`, URL `http://jenkins:8080/sonarqube-webhook/` > **Create**.

## 3. Set up Jenkins (http://localhost:8080)
1. Get the unlock password:
   ```bash
   docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```
2. Paste it > **Install suggested plugins** > create your admin user > **Save and Finish**.
3. **Manage Jenkins** > **Credentials** > **System** > **Global credentials** > **Add Credentials**:
   Kind **Secret text**, Secret = the SonarQube token, ID `sonar-token` > **Create**.
4. **Manage Jenkins** > **System** > **SonarQube servers**: tick **Environment variables**,
   **Add SonarQube**: Name `sonarqube`, Server URL `http://sonarqube:9000`,
   token `sonar-token` > **Save**.
5. **Manage Jenkins** > **Tools** > **SonarQube Scanner installations** > **Add**:
   Name `sonar-scanner`, tick **Install automatically** > **Save**.

## 4. Create the pipeline job
1. **New Item** > name `spendwise` > **Pipeline** > OK.
2. **Triggers**: tick **Poll SCM**, Schedule `H/2 * * * *`.
3. **Pipeline**: Definition **Pipeline script from SCM**, SCM **Git**,
   Repository URL `https://github.com/mahathis-07/spend-wise-devops.git`,
   Branch `*/main`, Script Path `Jenkinsfile` > **Save**.
4. Click **Build Now**. When all stages are green, open http://localhost:5000.

## Why it works on Mac and Windows
- Jenkins runs inside a Linux container, so the Jenkinsfile only needs `sh` commands.
- The Docker socket (`/var/run/docker.sock`) is shared into Jenkins, so Jenkins can use
  the laptop's Docker to build and run the app.
- Jenkins and SonarQube are on the same Docker network, so they reach each other by
  name (`http://sonarqube:9000`, `http://jenkins:8080`).

## Stop / start later
```bash
cd devops
docker compose stop     # stop (keeps settings)
docker compose start    # start again
```
