# cerbos 0.58

Cerbos 0.58.0, decides who may do what, for apps with many roles. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port / variable | What |
|---|---|
| `/policies` | The rules (YAML): a ConfigMap, or change the settings to read them from Git or PostgreSQL |
| `/etc/cerbos/config.yaml` | Settings |
| 3592, 3593 | HTTP (`/api/check/resources`, `/_cerbos/health`, `/_cerbos/metrics`) and gRPC |

`cerbos compile /policies` tests the rules.
