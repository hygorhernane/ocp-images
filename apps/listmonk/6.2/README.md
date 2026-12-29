# listmonk 6.2

listmonk 6.2.0, newsletters and mailing lists. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Needs PostgreSQL. Create or update the database first, as an init container or a Job: `listmonk --config "" --install --idempotent --yes`, then `listmonk --config "" --upgrade --yes`.

| Path / port / variable | What |
|---|---|
| `/listmonk/uploads` | Pictures: needs a volume, or S3 in the settings |
| 9000 | Web page (`/admin`), public pages and API (`/health`) |
| `LISTMONK_db__host`, `__port`, `__user`, `__password`, `__database`, `__ssl_mode` | Database (two underscores) |
| `LISTMONK_ADMIN_USER`, `LISTMONK_ADMIN_PASSWORD` | First administrator, read by `--install`. Without them the first visitor of `/admin` makes the account |
