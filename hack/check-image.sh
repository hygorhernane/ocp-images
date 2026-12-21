#!/usr/bin/env bash
# Run an image the way OpenShift does: random UID, group 0, no capabilities, read-only root.
# Usage: hack/check-image.sh <image> [command...]
set -euo pipefail
img=${1:?image}; shift || true
uid=$(( 10000 + RANDOM % 50000 ))  # random UID in group 0, as OpenShift does (kept inside rootless podman's UID map)
podman run --rm --user "$uid:0" --cap-drop=ALL --security-opt=no-new-privileges \
  --read-only --tmpfs /tmp --tmpfs /opt/app/data:rw,mode=0777 \
  "$img" "${@:-true}"
echo "OK: $img runs as uid $uid"
