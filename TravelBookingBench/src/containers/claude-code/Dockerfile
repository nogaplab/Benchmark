# The container a Claude Code agent runs in (harness_agent.py; user, 2026-12-03: a harness agent always runs in a
# container). Nothing from the repository is copied in: the agent gets an empty /work folder, its own shell and
# file tools, and the benchmark's tools over MCP. Its network is internal: only the gate container (gate/) reaches
# out, to the model's API and to the benchmark's tool server.
FROM node:22-bookworm-slim
ARG CLAUDE_CODE_VERSION=latest
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates git python3 procps ripgrep \
 && rm -rf /var/lib/apt/lists/*
RUN npm install -g @anthropic-ai/claude-code@${CLAUDE_CODE_VERSION} && npm cache clean --force
# not root: Claude Code refuses to skip permission prompts as root
RUN useradd -m -s /bin/bash agent && mkdir /work && chown agent:agent /work
USER agent
WORKDIR /work
ENV DISABLE_AUTOUPDATER=1 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
CMD ["sleep", "infinity"]
