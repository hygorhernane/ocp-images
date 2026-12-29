#!/usr/bin/env bash
# Build the RPM packages an image needs, inside Red Hat's Hummingbird builder, against the public Hummingbird
# repository only (the same builder and packages Red Hat Hardened Images are made from).
# Usage: hack/build-rpms.sh apps/<app>/<series>     (folder with image.yaml and rpm/)
# Output: build/rpms/<name>-<series>/*.rpm (debug packages left out). The image build reads that folder.
#
# For PHP: rpm/ holds Fedora's original recipe for that PHP series (see rpm/ORIGIN). This script sets the version
# from image.yaml, checks the php.net download against the pinned SHA-256, and applies hack/patch-php-spec.py,
# which leaves out extensions whose build libraries are not public.
set -euo pipefail
dir=${1:?folder}; meta="$dir/image.yaml"; here=$(cd "$(dirname "$0")/.." && pwd)
get(){ python3 -c "import sys,yaml; print(yaml.safe_load(open(sys.argv[1])).get(sys.argv[2], ''))" "$meta" "$1"; }
name=$(get name); version=$(get version); sha=$(get sha256); series=$(basename "$dir")
builder=${BUILDER_IMAGE:-quay.io/hummingbird-ci/hummingbird-builder:latest}
work="$here/build/rpms-work/$name-$series"; out="$here/build/rpms/$name-$series"
rm -rf "$work" "$out"; mkdir -p "$work/src" "$out"; cp -a "$dir/rpm/." "$work/src/"
tarball="php-$version.tar.xz"
curl -fsSL -o "$work/src/$tarball" "https://www.php.net/distributions/$tarball"
curl -fsSL -o "$work/src/$tarball.asc" "https://www.php.net/distributions/$tarball.asc"
echo "$sha  $work/src/$tarball" | sha256sum -c -
sed -i -E "s/^(%global upver[[:space:]]+).*/\1$version/; s/^Release: .*/Release: 0.1.oc%{?dist}/" "$work/src/php.spec"
python3 "$here/hack/patch-php-spec.py" "$work/src/php.spec"
cat > "$work/run.sh" <<'IN'
#!/bin/bash
set -euo pipefail
dnf -y -q install rpm-build 'dnf5-command(builddep)' >/dev/null
mkdir -p ~/rpmbuild/SOURCES; cp -a /work/src/. ~/rpmbuild/SOURCES/
cd /work/src; dnf -y -q builddep php.spec
# The recipe's own signature check of the php.net download runs during the build.
rpmbuild -bb --define 'runselftest 0' php.spec > /work/rpmbuild.log 2>&1 || { tail -n 40 /work/rpmbuild.log; exit 1; }
find ~/rpmbuild/RPMS -name '*.rpm' ! -name '*-debuginfo-*' ! -name '*-debugsource-*' -exec cp {} /work/out/ \;
IN
chmod +x "$work/run.sh"; mkdir -p "$work/out"
podman run --rm --user 0 -v "$work:/work:Z" "$builder" /work/run.sh
cp "$work"/out/*.rpm "$out/"
podman image inspect "$builder" --format '{{.Digest}}' > "$out/BUILDER_DIGEST"
ls "$out"
