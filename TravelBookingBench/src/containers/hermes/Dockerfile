# The container Nous Research's Hermes Agent runs in as the agent, for GLM, Kimi and Qwen (harness_agent.py,
# HermesHarness; user, 2026-12-27). As for Claude Code (claude-code/Dockerfile): nothing of the benchmark's data or
# code, an empty /work, an internal network whose only way out is the gate container. The one file copied in is
# tbb_hermes.py, which starts Hermes and reports its steps: Hermes's own command line prints only the last text.
# Hermes's settings (~/.hermes/config.yaml) and our prompt are written when an episode starts.
# The full python image already has curl, git and procps, so nothing is installed with apt.
FROM python:3.12-bookworm
ARG CLI_VERSION=0.19.0
# a computer whose way to the internet is a proxy with its own certificate: harness_agent.py passes it to the build
COPY extra-ca.crt /tmp/extra-ca.crt
RUN if [ -s /tmp/extra-ca.crt ]; then export PIP_CERT=/tmp/extra-ca.crt; fi; \
    pip install --no-cache-dir --disable-pip-version-check "hermes-agent[mcp]==${CLI_VERSION}"
RUN useradd -m -s /bin/bash agent && mkdir /work && chown agent:agent /work
COPY --chmod=0644 tbb_hermes.py /opt/tbb_hermes.py
USER agent
WORKDIR /work
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
CMD ["sleep", "infinity"]
