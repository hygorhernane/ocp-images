# postgres-exporter 0.21

postgres_exporter 0.21.1, Prometheus metrics of PostgreSQL. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Runs beside PostgreSQL (the hardened `hi/postgresql` image, CloudNativePG, or an outside server).

| Port / variable | What |
|---|---|
| 9187 | `/metrics` |
| `DATA_SOURCE_URI`, `DATA_SOURCE_USER`, `DATA_SOURCE_PASS_FILE` | `host:5432/postgres?sslmode=disable`, a user with the `pg_monitor` role, its password file |
