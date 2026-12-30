#!/bin/sh
# UPSTREAM: host:port of the proxy this computer itself must go through, if there is one; the allow-list still holds
# ALLOW: host names, separated by commas (e.g. api.anthropic.com); MCP_PORT: the tool server's port on this computer
set -e
: > /tmp/allow
for h in $(echo "$ALLOW" | tr ',' ' '); do
  echo "^$(echo "$h" | sed 's/\./[.]/g')\$" >> /tmp/allow
done
chmod 644 /tmp/allow
socat TCP-LISTEN:8800,fork,reuseaddr TCP:host.docker.internal:"${MCP_PORT}" &
[ -n "$UPSTREAM" ] && echo "Upstream http $UPSTREAM" >> /etc/tinyproxy/tinyproxy.conf
exec tinyproxy -d -c /etc/tinyproxy/tinyproxy.conf
