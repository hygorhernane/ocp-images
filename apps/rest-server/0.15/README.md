# rest-server 0.15

restic REST server 0.15.0, backup target for restic. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Users come from `/data/.htpasswd` (bcrypt); without that file nobody can log in. Useful arguments, added after the defaults: `--append-only` (clients can't delete backups), `--private-repos`, `--prometheus`.

| Path / port | What |
|---|---|
| `/data` | Backup repositories and `.htpasswd`: needs a volume |
| 8000 | restic REST protocol |
