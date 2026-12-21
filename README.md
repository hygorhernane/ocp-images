# Hardened container images for OpenShift

Free, open container images for complex applications, built on **Red Hat Universal Base Images** (UBI) and other
redistributable Red Hat compatible bases, and made to run on **OpenShift** without extra permissions. They are the
images used by the Helm charts in [hygorhernane/ocp-charts](https://github.com/hygorhernane/ocp-charts).

- **Runs as any UID.** Non-root, group 0 owns writable paths, so OpenShift's random UIDs (`restricted-v2`) just
  work. Every image is tested with a random UID, no capabilities and a read-only root filesystem.
- **Small and clean.** Runtime only: build tools stay in builder stages. Bases are pinned by digest.
- **Verifiable.** Every image is scanned, ships an SBOM (SPDX) and is signed with cosign (keyless, Sigstore).
- **Kept current.** Rebuilt when the app or the base image has a release; `revision` tracks rebuilds of the same
  app version.

## Bases

| Base | Used when |
|---|---|
| `registry.access.redhat.com/ubi9/ubi-minimal`, `ubi10/ubi-minimal` | Default |
| `ubi9/ubi-micro`, `ubi10/ubi-micro` | Static binaries |
| Hummingbird (Red Hat minimal hardened images) | When the stack is available there |
| Fedora | When the app needs newer packages than UBI ships |

RHEL subscription images are never used: they cannot be redistributed.

## Images

| Image | Versions | Chart |
|---|---|---|
| _first images in progress: openDesk components, Moodle, GLPI_ | | |

## Use

```sh
podman pull quay.io/hygorhernane/<image>:<version>
# verify the signature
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
| `hack/check-image.sh` | Runs an image like OpenShift: random UID, group 0, no capabilities, read-only root |

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

Build files: Apache-2.0. Each image contains software under its own licence, listed in `image.yaml` and the SBOM.
Application names and logos belong to their owners; these images are not affiliated with or endorsed by them or
by Red Hat.
