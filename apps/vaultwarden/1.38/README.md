# vaultwarden 1.38

Vaultwarden 1.38.0, a password manager for teams, on Red Hat's hardened C runtime. It's built from the project's source with its lock file; the web page is the project's own build 2026.11.5. Both are checked against their checksums. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The Bitwarden programs for the browser, the desktop and the phone work with it. Vaultwarden is not made by Bitwarden.

| Path / port / variable | What |
|---|---|
| `/data` | Keys, attachments and, without `DATABASE_URL`, the SQLite database: needs a volume. **Losing the keys signs everybody out** |
| 8080 | Web page; `/alive` |
| `DOMAIN` | Public address with `https://`: the browser programs refuse plain HTTP |
| `DATABASE_URL` | `postgresql://user:password@host:5432/db`; also MySQL and MariaDB |
| `SIGNUPS_ALLOWED` | `false` after the first accounts; then invite people |
| `ADMIN_TOKEN` | Opens `/admin`; make it with `vaultwarden hash` |
| `SMTP_HOST`, `SMTP_FROM`, `SMTP_PORT`, `SMTP_SECURITY`, `SMTP_USERNAME`, `SMTP_PASSWORD` | Mail server |

Run one pod: it tells the open programs about changes itself.
