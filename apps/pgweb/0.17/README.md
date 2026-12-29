# pgweb 0.17

pgweb 0.17.0, small web page to look into PostgreSQL. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / variable | What |
|---|---|
| 8081 | Web page |
| `PGWEB_DATABASE_URL` | `postgres://user:password@host:5432/db`, from a Secret. Use a role that may only read |
| `PGWEB_AUTH_USER`, `PGWEB_AUTH_PASS` | Password for the page: set them, or anyone who reaches it can use the database |
| `--readonly` | Argument: refuses to change data |
| `--sessions` | Argument: each visitor gives their own connection |
