# ntfy 2.40

ntfy 2.40.0, push notifications to phones and desktops over HTTP. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Send with `curl -d "Backup done" https://ntfy.example.com/backups`; Alertmanager can call it as a webhook.

| Path / port / variable | What |
|---|---|
| `/var/lib/ntfy` | Message cache, attachments and users |
| 8080 | Web app and API (`/v1/health`) |
| `NTFY_BASE_URL` | Public address: set it |
| `NTFY_AUTH_FILE`, `NTFY_AUTH_DEFAULT_ACCESS` | `/var/lib/ntfy/user.db` and `deny-all` to require a login; without them every topic is public |
