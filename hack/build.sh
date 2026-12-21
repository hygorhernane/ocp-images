#!/usr/bin/env bash
# Build an image locally with podman.
# Usage: hack/build.sh apps/<app>/<series>   (folder with Containerfile + image.yaml)
set -euo pipefail
dir=${1:?folder}; meta="$dir/image.yaml"
get(){ python3 -c "import sys,yaml; print(yaml.safe_load(open(sys.argv[1]))[sys.argv[2]])" "$meta" "$1"; }
name=$(get name); version=$(get version); rev=$(get revision); base=$(get base)
tag="${REGISTRY:-quay.io/hygorhernane}/$name:$version-$rev"
podman build --pull=newer -f "$dir/Containerfile" \
  --build-arg BASE_IMAGE="$base" --build-arg APP_VERSION="$version" --build-arg REVISION="$rev" \
  -t "$tag" -t "${tag%-*}" "$dir"
echo "$tag"
