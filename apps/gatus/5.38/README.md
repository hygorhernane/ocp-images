# gatus 5.38

Gatus 5.38.0, a status page that checks your services over HTTP, TCP, DNS and more, and sends alerts. Built from the project's source on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port | What |
|---|---|
| `/etc/gatus/config.yaml` | What to check: mount your own file |
| `/data` | SQLite history: needs a volume (PostgreSQL is possible) |
| 8080 | Status page, API, `/health`; `/metrics` with `metrics: true` |

ICMP checks need rights that OpenShift does not give to normal pods.
