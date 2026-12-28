#!/bin/sh
# UPSTREAM: host:port of the proxy this computer itself must go through, if there is one; the allow-list still holds
# ALLOW: host names, separated by commas (e.g. api.anthropic.com); MCP_PORT: the tool server's port on this computer
set -e
: > /tmp/allow
for h in $(echo "$ALLOW" | tr ',' ' '); do
  echo "^$(echo "$h" | sed 's/\./[.]/g')\$" >> /tmp/allow
done
chmod 644 /tmp/allow
if [ -S /mcp.sock ]; then
  socat TCP-LISTEN:8800,fork,reuseaddr UNIX-CONNECT:/mcp.sock &
else
  socat TCP-LISTEN:8800,fork,reuseaddr TCP:host.docker.internal:"${MCP_PORT}" &
fi
# Retain the Cloud egress policy after applying the narrower agent filter.
if [ -n "$UPSTREAM" ]; then
  echo "Upstream http $UPSTREAM" >> /etc/tinyproxy/tinyproxy.conf
elif [ -n "${HTTPS_PROXY:-}" ]; then
  upstream=$(printf '%s' "$HTTPS_PROXY" | sed -En 's|^http://([A-Za-z0-9.-]+:[0-9]+)/?$|\1|p')
  [ -n "$upstream" ] || { echo 'Unsupported upstream proxy' >&2; exit 1; }
  echo "Upstream http $upstream" >> /etc/tinyproxy/tinyproxy.conf
fi
exec tinyproxy -d -c /etc/tinyproxy/tinyproxy.conf
