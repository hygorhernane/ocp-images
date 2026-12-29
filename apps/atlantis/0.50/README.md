# atlantis 0.50

Atlantis 0.50.0, the project's own binary (checked against its checksum) with OpenTofu from Red Hat's hardened image. No package manager; runs as any UID with a read-only root (`/tmp` must be writable).

Terraform isn't included, because of its licence. With `ATLANTIS_DEFAULT_TF_DISTRIBUTION=terraform` Atlantis downloads the version each project asks for.

| Path / port / variable | What |
|---|---|
| `/var/lib/atlantis` | Checked-out repositories, plans, locks: needs a volume |
| 4141 | Webhooks (`/events`), web page, `/healthz` |
| `ATLANTIS_REPO_ALLOWLIST` | Repositories it serves: `github.com/org/*` |
| `ATLANTIS_GH_USER`, `ATLANTIS_GH_TOKEN`, `ATLANTIS_GH_WEBHOOK_SECRET` | GitHub; the `GITLAB`, `GITEA` and `BITBUCKET` ones are alike |
| `ATLANTIS_ATLANTIS_URL` | Its public address |
| `ATLANTIS_WEB_BASIC_AUTH`, `ATLANTIS_WEB_USERNAME`, `ATLANTIS_WEB_PASSWORD` | Login for the web page |
