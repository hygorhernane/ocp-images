#!/bin/sh
# clamav-entrypoint clamd | freshclam | <any command>
#   clamd      waits until signatures exist in /var/lib/clamav, then runs clamd in the foreground
#   freshclam  updates signatures now, then every CLAMAV_UPDATE_CHECKS times a day (default 12) in the foreground
set -eu
case "${1:-clamd}" in
  clamd)
    until ls /var/lib/clamav/*.c[lv]d >/dev/null 2>&1; do echo "waiting for signatures in /var/lib/clamav"; sleep 10; done
    exec clamd --foreground=yes --config-file=/etc/clamd.conf ;;
  freshclam)
    exec freshclam --foreground=yes --config-file=/etc/freshclam.conf --daemon --checks="${CLAMAV_UPDATE_CHECKS:-12}" ;;
  *) exec "$@" ;;
esac
