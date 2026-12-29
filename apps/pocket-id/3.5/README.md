# pocket-id 3.5

Pocket ID 3.5.0, sign-in for all your apps with passkeys instead of passwords. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The first visit to `/setup` makes the administrator, so do it right after the installation. Passkeys only work over HTTPS.

| Path / port / variable | What |
|---|---|
| `/app/data` | SQLite database, keys and pictures: needs a volume |
| 1411 | Web page; `/healthz` |
| `APP_URL` | Public address with `https://` |
| `ENCRYPTION_KEY` | Random string of 16 characters or more: keep it |
| `DB_CONNECTION_STRING` | `postgres://user:password@host:5432/db` instead of SQLite |
| `TRUST_PROXY` | `true` behind a Route |
