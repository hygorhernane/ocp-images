#!/usr/bin/env bash
# Build an image locally with podman.
# Usage: hack/build.sh apps/<app>/<series>   (folder with Containerfile + image.yaml)
set -euo pipefail
dir=${1:?folder}; meta="$dir/image.yaml"
get(){ python3 -c "import sys,yaml; print(yaml.safe_load(open(sys.argv[1])).get(sys.argv[2], ''))" "$meta" "$1"; }
name=$(get name); version=$(get version); rev=$(get revision); base=${BASE_IMAGE:-$(get base)}
tag="${REGISTRY:-quay.io/hygorhernane}/$name:$version-$rev"
# Images with their own packages (an rpm/ folder, or "rpms: <set>" in image.yaml) read them from hack/build-rpms.sh output.
ctx=()
rpmset=$(get rpms); [ -z "$rpmset" ] && [ -d "$dir/rpm" ] && rpmset="$name-$(basename "$dir")"
if [ -n "$rpmset" ]; then
  rpms="$(cd "$(dirname "$0")/.." && pwd)/build/rpms/$rpmset"
  ls "$rpms"/*.rpm >/dev/null 2>&1 || { echo "no packages in $rpms: run hack/build-rpms.sh $dir first" >&2; exit 1; }
  ctx=(--build-context "rpms=$rpms")
  case "$name" in php|php-fpm) ctx+=(--build-arg PHP_RELEASE="$version");; esac
fi
[ -n "${NO_CACHE:-}" ] && ctx+=(--no-cache)   # full rebuild: fresh packages in every stage
podman build --pull=newer "${ctx[@]}" -f "$dir/Containerfile" \
  --build-arg BASE_IMAGE="$base" --build-arg APP_VERSION="$version" --build-arg REVISION="$rev" --build-arg APP_SHA256="$(get sha256)" \
  -t "$tag" -t "${tag%-*}" "$dir"
echo "$tag"
