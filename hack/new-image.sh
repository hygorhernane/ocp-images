#!/usr/bin/env bash
# Create apps/<name>/<series> from scaffold/image.
# Usage: hack/new-image.sh <name> <series>   e.g. hack/new-image.sh moodle 5.1
set -euo pipefail
name=${1:?name}; series=${2:?series}
root=$(cd "$(dirname "$0")/.." && pwd); dst="$root/apps/$name/$series"
[[ -e $dst ]] && { echo "exists: $dst" >&2; exit 1; }
mkdir -p "$(dirname "$dst")"; cp -r "$root/scaffold/image" "$dst"
grep -rl APP_NAME "$dst" | xargs sed -i "s|APP_NAME|$name|g"
echo "created $dst"
