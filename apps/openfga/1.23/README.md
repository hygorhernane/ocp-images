# openfga 1.23

OpenFGA 1.23.1, fine-grained authorization server (Zanzibar model). It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Keeps everything in memory unless a database is set. For production use PostgreSQL: run `openfga migrate` once (an init container or a Job), then `openfga run`.

| Port / variable | What |
|---|---|
| 8080, 8081, 2112 | HTTP API (`/healthz`), gRPC, Prometheus metrics |
| `OPENFGA_DATASTORE_ENGINE`, `OPENFGA_DATASTORE_URI` | `postgres` and `postgres://user:password@host:5432/openfga` |
| `OPENFGA_AUTHN_METHOD`, `OPENFGA_AUTHN_PRESHARED_KEYS` | `preshared` and the keys: without them the API is open |
