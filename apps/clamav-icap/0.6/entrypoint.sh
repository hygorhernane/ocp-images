#!/bin/bash
# Runs c-icap so that it never passes files unscanned.
#
# c-icap registers its clamd engine only at start, and only if clamd answers then; without it, virus_scan answers
# "204 allowed" for every file. So this script (1) starts c-icap only after clamd answers PING, and (2) watches clamd
# while c-icap runs: if clamd stops answering, it stops c-icap and exits, which closes the ICAP port (clients get an
# error, not a pass) and lets Kubernetes restart the container, which waits for clamd again.
#
# Settings: CLAMD_HOST / CLAMD_PORT (default 127.0.0.1:3310), C_ICAP_SCAN_DIR (default /scan; clamd must see the
# same folder: same pod, shared emptyDir), C_ICAP_DEBUG_LEVEL (default 1), CLAMD_CHECK_INTERVAL (seconds, default 5).
set -euo pipefail
host=${CLAMD_HOST:-127.0.0.1}; port=${CLAMD_PORT:-3310}
scan_dir=${C_ICAP_SCAN_DIR:-/scan}; interval=${CLAMD_CHECK_INTERVAL:-5}

clamd_ok() {
  local reply
  { exec 3<>"/dev/tcp/$host/$port"; } 2>/dev/null || return 1
  printf 'zPING\0' >&3
  IFS= read -r -t 5 -d '' reply <&3 || true
  exec 3>&- 3<&-
  [ "$reply" = "PONG" ]
}

mkdir -p /tmp/c-icap "$scan_dir"
cat > /tmp/c-icap/clamd.conf <<CONF
TmpDir $scan_dir
clamd_mod.ClamdHost $host
clamd_mod.ClamdPort $port
CONF

until clamd_ok; do echo "c-icap: waiting for clamd at $host:$port"; sleep 3; done
echo "c-icap: clamd answers; starting"

/usr/sbin/c-icap -N -f /etc/c-icap/c-icap.conf -D -d "${C_ICAP_DEBUG_LEVEL:-1}" &
pid=$!
trap 'kill -TERM "$pid" 2>/dev/null; wait "$pid"; exit 0' TERM INT

fails=0
while kill -0 "$pid" 2>/dev/null; do
  sleep "$interval"
  if clamd_ok; then fails=0; else fails=$((fails + 1)); fi
  if [ "$fails" -ge 2 ]; then
    echo "c-icap: clamd at $host:$port stopped answering; stopping c-icap so no file passes unscanned" >&2
    kill -TERM "$pid" 2>/dev/null; wait "$pid" || true
    exit 1
  fi
done
wait "$pid"
