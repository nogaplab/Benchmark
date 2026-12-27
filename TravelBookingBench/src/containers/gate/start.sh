#!/bin/sh
# ALLOW: host names, separated by commas (e.g. api.anthropic.com); MCP_PORT: the tool server's port on this computer
set -e
: > /tmp/allow
for h in $(echo "$ALLOW" | tr ',' ' '); do
  echo "^$(echo "$h" | sed 's/\./\./g')\$" >> /tmp/allow
done
chmod 644 /tmp/allow
socat TCP-LISTEN:8800,fork,reuseaddr TCP:host.docker.internal:"${MCP_PORT}" &
exec tinyproxy -d -c /etc/tinyproxy/tinyproxy.conf
