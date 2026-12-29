# authelia 4.39

Authelia 4.39.28, sign-in portal with second factor and OpenID Connect. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

Needs a configuration file. Secrets can come from files: add `_FILE` to the variable name.

| Path / port / variable | What |
|---|---|
| `/config/configuration.yml` | Configuration, from a ConfigMap |
| `/config` | SQLite database, when PostgreSQL is not used: needs a volume |
| 9091 | Portal and API (`/api/health`) |
| `AUTHELIA_SESSION_SECRET`, `AUTHELIA_STORAGE_ENCRYPTION_KEY`, `AUTHELIA_IDENTITY_VALIDATION_RESET_PASSWORD_JWT_SECRET` | Random strings; the storage key must never change |
