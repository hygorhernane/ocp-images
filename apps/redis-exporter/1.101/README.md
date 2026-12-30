# redis-exporter 1.101

redis_exporter 1.101.0, Prometheus metrics of Valkey and Redis. Built from the project's source with a current Go, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / variable | What |
|---|---|
| 9121 | `/metrics` (`/health`) |
| `REDIS_ADDR` | `redis://valkey:6379`, `rediss://` for TLS |
| `REDIS_USER`, `REDIS_PASSWORD` or `REDIS_PASSWORD_FILE` | Login |
