#!/bin/sh
# Works with any UID: OpenShift runs the container as a random UID in group 0.
set -eu
if ! whoami >/dev/null 2>&1 && [ -w /etc/passwd ]; then
  echo "app:x:$(id -u):0:app:/opt/app:/sbin/nologin" >> /etc/passwd
fi
touch /opt/app/data/.write-test && rm -f /opt/app/data/.write-test
echo "uid=$(id -u) gid=$(id -g) data writable"
exec "$@"
