# Contributing

1. Open an issue first for a new image.
2. New image: `hack/new-image.sh <app> <series>`, then edit `Containerfile` and `image.yaml`.
3. Rules for every image:
   - Base from the table in the README; never a RHEL subscription image.
   - Non-root (`USER 1001`), group 0 owns writable paths with `chmod g=u`; listen on 8080 or higher.
   - Upstream downloads are checked with a SHA256 checksum.
   - Runtime only: compilers and package caches stay in a builder stage.
   - OCI and OpenShift labels filled (`name`, `version`, `release`, `summary`, `io.k8s.display-name`).
4. Before opening a pull request:
   ```sh
   hack/build.sh apps/<app>/<series>
   hack/check-image.sh quay.io/hygorhernane/<app>:<version>-<revision> <command>
   ```
5. Rebuild of the same app version: bump `revision` in `image.yaml`.
6. Commits are signed off (`git commit -s`), certifying the
   [Developer Certificate of Origin](https://developercertificate.org/).
