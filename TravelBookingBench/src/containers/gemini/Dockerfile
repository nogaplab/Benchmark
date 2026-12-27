# The container Google's Gemini command line runs in as the agent (harness_agent.py, GeminiHarness; user,
# 2026-12-13). As for Claude Code (claude-code/Dockerfile): nothing from the repository, an empty /work, an
# internal network whose only way out is the gate container. The CLI's settings (~/.gemini/settings.json: the
# benchmark's tool server, the web tools off) and our prompt (/work/GEMINI.md) are written when an episode starts.
FROM node:22-bookworm-slim
ARG CLI_VERSION=latest
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl git python3 procps ripgrep \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g @google/gemini-cli@${CLI_VERSION} && npm cache clean --force
RUN useradd -m -s /bin/bash agent && mkdir /work && chown agent:agent /work
USER agent
WORKDIR /work
ENV GEMINI_CLI_TRUST_WORKSPACE=true
CMD ["sleep", "infinity"]
