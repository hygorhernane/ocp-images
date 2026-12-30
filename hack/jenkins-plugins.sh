#!/bin/bash
# Renews the list of Jenkins plugins: reads plugins.txt (the plugins we chose) and writes plugins.lock (these and all
# they need: name, version, SHA-256 from Jenkins' own update centre). Run it for a new Jenkins and for plugin fixes.
# Usage: hack/jenkins-plugins.sh [apps/jenkins/<series>]      Needs podman (Java runs in Red Hat's image), python3, curl.
set -euo pipefail; cd "$(dirname "$0")/.."
d=${1:-$(ls -d apps/jenkins/* | sort -V | tail -1)}; v=$(sed -n 's/^version: *"\(.*\)"/\1/p' "$d/image.yaml")
tool=2.17.0 sum=791f4b82363b6ee5686c180cb203237b4452d25154102caa3c960d662714f497; w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
curl -fsSL -o "$w/tool.jar" "https://github.com/jenkinsci/plugin-installation-manager-tool/releases/download/$tool/jenkins-plugin-manager-$tool.jar"
echo "$sum  $w/tool.jar" | sha256sum -c --quiet -; grep -v '^#' "$d/plugins.txt" > "$w/plugins.txt"; chmod -R a+rwX "$w"
podman run --rm -v "$w:/w:z" -e HOME=/tmp --entrypoint java registry.access.redhat.com/hi/openjdk:21-runtime -jar /w/tool.jar --jenkins-version "$v" \
  --plugin-file /w/plugins.txt --plugin-download-directory /tmp/p --no-download --list > "$w/list.txt" 2> "$w/err.txt" || { cat "$w/err.txt"; exit 1; }
python3 -I - "$w/list.txt" > "$w/plugins.lock" <<'P'
import base64,json,sys,urllib.request
want=[l.split() for l in open(sys.argv[1]).read().split('Resulting plugin list:')[1].strip().split('\n') if len(l.split())==2]
r=urllib.request.Request('https://updates.jenkins.io/current/plugin-versions.json',headers={'User-Agent':'generic-client'})
known=json.load(urllib.request.urlopen(r,timeout=60))['plugins']
print('# name version sha256; made by hack/jenkins-plugins.sh from plugins.txt')
for n,v in want: print(n,v,base64.b64decode(known[n][v]['sha256']).hex())
P
[ "$(wc -l < "$w/plugins.lock")" -gt "$(wc -l < "$w/plugins.txt")" ] || { echo "the new list is too short"; exit 1; }
diff <(cut -d' ' -f1,2 "$d/plugins.lock" 2>/dev/null) <(cut -d' ' -f1,2 "$w/plugins.lock") || true
cat "$w/plugins.lock" > "$d/plugins.lock"; echo "$d/plugins.lock: $(grep -vc '^#' "$d/plugins.lock") plugins. If it changed: raise the revision, build, test."
