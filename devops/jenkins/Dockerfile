FROM jenkins/jenkins:lts-jdk21

USER root

# Python so Jenkins can run our tests
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-venv python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Docker CLI so Jenkins can build and run our app image
COPY --from=docker:27-cli /usr/local/bin/docker /usr/local/bin/docker

# Plugins we need
RUN jenkins-plugin-cli --plugins sonar workflow-aggregator git junit pipeline-stage-view
