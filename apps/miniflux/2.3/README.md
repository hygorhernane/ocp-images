# miniflux 2.3

Miniflux 2.3.7, minimalist feed reader. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Needs PostgreSQL. The database is created or updated at each start.

| Port / variable | What |
|---|---|
| 8080 | Web page and API (`/healthcheck`) |
| `DATABASE_URL` or `DATABASE_URL_FILE` | `postgres://user:password@host/miniflux?sslmode=disable` |
| `CREATE_ADMIN`, `ADMIN_USERNAME`, `ADMIN_PASSWORD_FILE` | First administrator |
| `BASE_URL` | Public address |
