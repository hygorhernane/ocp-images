# renovate 45.58

Renovate 45.58.1, opens merge requests when software has new versions, on Red Hat's hardened Node.js 24. It's the project's own npm package, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Looks through your Git projects for images, charts, actions and packages with a new version and opens a merge request for each. It runs once and ends: use a CronJob.

| Variable / path | What |
|---|---|
| `RENOVATE_PLATFORM`, `RENOVATE_ENDPOINT` | `gitlab`, `github`, `forgejo`, `gitea`, ...; the address of its API |
| `RENOVATE_TOKEN` | An access key of an own account for Renovate, from a Secret |
| `RENOVATE_REPOSITORIES` or `RENOVATE_AUTODISCOVER=true` | Which projects |
| `RENOVATE_CONFIG_FILE` | Other settings, mounted from a ConfigMap |
| `RENOVATE_DRY_RUN=full` | Only says what it would do |
| `/tmp` | Works here: an emptyDir with room for your projects |

The image has Git and Node.js. It updates files by itself (Helm `values.yaml`, Containerfile, Argo CD, Tekton, `package.json` ...); lock files that need another program, such as Go or Composer, aren't refreshed.
