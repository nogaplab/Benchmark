# The gate: the only container of an episode with a way out (harness_agent.py). The agent's container is on an
# internal network with no route out; the gate is on that network and on the normal one, and offers two things:
#   port 8888  an HTTP proxy that lets through only the hosts in ALLOW (the model's API), nothing else
#   port 8800  the benchmark's tool server, passed on to this computer (host.docker.internal:MCP_PORT)
FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends tinyproxy-bin socat
COPY tinyproxy.conf /etc/tinyproxy/tinyproxy.conf
COPY start.sh /start.sh
RUN chmod +x /start.sh
EXPOSE 8888 8800
CMD ["/start.sh"]
