# The container OpenAI's Codex command line runs in as the agent (harness_agent.py, CodexHarness; user, 2026-12-13).
# As for Claude Code (claude-code/Dockerfile): nothing from the repository, an empty /work, an internal network
# whose only way out is the gate container. Codex's settings (~/.codex/config.toml: the benchmark's tool server,
# our prompt, web search off) are written when an episode starts.
FROM node:22-bookworm-slim
ARG CLI_VERSION=latest
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl git python3 procps ripgrep \
 && rm -rf /var/lib/apt/lists/*
RUN --mount=type=secret,id=ca NODE_EXTRA_CA_CERTS=/run/secrets/ca npm install -g @openai/codex@${CLI_VERSION} && npm cache clean --force
RUN useradd -m -s /bin/bash agent && mkdir /work && chown agent:agent /work
USER agent
WORKDIR /work
CMD ["sleep", "infinity"]
