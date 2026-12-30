# Hardened container images for OpenShift

Free, open container images for complex applications, built on **Red Hat Hardened Images** where Red Hat offers the
runtime, and on **Red Hat Universal Base Images** (UBI) for the few that need more. Made to run on **OpenShift** without extra
permissions. They are the images used by the Helm charts in [hygorhernane/ocp-charts](https://github.com/hygorhernane/ocp-charts).

> **Status:** the build files of all images are here and tested, on Podman and on OpenShift. The images that
> the charts use are ready-made on [quay.io/hygorhernane](https://quay.io/user/hygorhernane); they are not signed yet. Build the
> others yourself, bases first,
> for example `hack/build-all.py php/8.5 php-fpm/8.5 matomo-fpm/6.0`; they end up in Podman as `localhost/ocp/<image>`.

- **Runs as any UID.** Non-root, group 0 owns writable paths, so OpenShift's random UIDs (`restricted-v2`) just
  work. Every image is tested with a random UID, no capabilities and a read-only root filesystem.
- **Small and clean.** Runtime only: build tools stay in builder stages. No image has a package
  manager; most have no shell, and those that need one for their start script have a small one.
- **Verifiable.** Upstream sources are checked against pinned checksums or signatures. Published images will be
  scanned, ship an SBOM (SPDX) and be signed with cosign (keyless, Sigstore).
- **Kept current.** Rebuilt when the app or the base image has a release; `revision` tracks rebuilds of the same
  app version.

## Bases

| Base | Used when |
|---|---|
| Red Hat Hardened Images (`registry.access.redhat.com/hi/*`) | Default: static programs, PHP, Python, Node.js, Java, Ruby, nginx, and apps that Red Hat hardens itself (NATS, Valkey, HAProxy, Memcached) |
| Red Hat Universal Base Images (UBI 10; UBI 9 for Cassandra) | The app needs a package the hardened ones do not have: ClamAV, Prosody, Collabora, GraphViz, Chromium's libraries, Java 17. Only what the app loads is left in the image |

Where UBI lacks a component, the upstream project's own signed or pinned build is used (for example Chromium from
Chrome for Testing, LibreOffice from The Document Foundation). RHEL subscription images are never used: they cannot
be redistributed.

## Images

See [CHANGELOG.md](CHANGELOG.md) for every image, its version and base, and what changed.

## Use

For the images that the charts use:

```sh
podman pull quay.io/hygorhernane/<image>:<version>
# once they are signed
cosign verify quay.io/hygorhernane/<image>:<version> \
  --certificate-identity-regexp 'https://github.com/hygorhernane/ocp-images/' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

Tags: `<version>-<revision>` (immutable) and `<version>` (moves to the latest revision). Pin by digest in
production.

## Layout

| Path | What |
|---|---|
| `apps/<app>/<series>/` | `Containerfile`, `image.yaml` metadata, `rootfs/` files |
| `scaffold/image/` | Starting point (`hack/new-image.sh <app> <series>`) |
| `hack/build.sh` | Local build with podman |
| `hack/build-rpms.sh` | Builds the RPM packages an image needs (PHP 8.1 to 8.4) in Red Hat's Hummingbird builder; run it before `hack/build.sh` for those images |
| `hack/patch-php-spec.py` | Adapts Fedora's PHP recipe to the public Hummingbird repository (used by `build-rpms.sh`) |
| `hack/check-image.sh` | Runs an image like OpenShift: random UID, group 0, no capabilities, read-only root |
| `hack/build-all.py` | Rebuilds every image in dependency order, several at a time; `NO_CACHE=1` for a full rebuild |
| `hack/check-all.py` | Runs every image like OpenShift and compares the version it reports with `image.yaml` |
| `hack/smoke-test.py` | Starts images like OpenShift and uses them for real (steps in `hack/smoke.yaml`); `JOBS=4` at a time, `CLEAN=1` removes the ones that pass |
| `hack/check-updates.py` | Asks every project for its newest release and lists the images that are behind (sources that can't be guessed are in `hack/updates.yaml`) |
| `hack/smoke-test-ocp.py` | The same tests on an OpenShift cluster, under `restricted-v2` with real volumes (`KUBECONFIG`, `NS`) |

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

Build files: Apache-2.0. Each image contains software under its own licence, listed in `image.yaml` and the SBOM.
Application names and logos belong to their owners; these images are not affiliated with or endorsed by them or
by Red Hat.
