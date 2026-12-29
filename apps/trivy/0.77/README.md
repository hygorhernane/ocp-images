# trivy 0.77

Trivy 0.77.0, vulnerability scanner, as a server or a command. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Starts as a server; clients run `trivy image --server http://trivy:4954 <image>`. Any other Trivy command works too (`trivy image`, `trivy fs`, `trivy k8s`).

| Path / port / variable | What |
|---|---|
| `/var/lib/trivy` | Vulnerability database cache |
| 4954 | Server (`/healthz`) |
| `TRIVY_DB_REPOSITORY` | Your mirror, when the cluster has no internet access |
| `TRIVY_TOKEN` | Token that clients must send |
