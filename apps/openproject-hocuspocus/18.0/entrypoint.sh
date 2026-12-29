#!/bin/sh
# SECRET (shared with OpenProject's "Hocuspocus secret") may come from SECRET_FILE. OPENPROJECT_URL and
# OPENPROJECT_HTTPS are passed through as they are (see the README).
set -e
if [ -n "${SECRET_FILE:-}" ]; then SECRET="$(cat "$SECRET_FILE")"; export SECRET; fi
[ -n "${SECRET:-}" ] || { echo "hocuspocus: SECRET (or SECRET_FILE) is required" >&2; exit 1; }
exec node node_modules/tsx/dist/cli.mjs src/index.ts "$@"
