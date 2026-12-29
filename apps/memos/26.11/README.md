# memos 26.11

Memos 26.11.3, quick notes, self-hosted. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The first account that signs up becomes the administrator, so sign up right after the installation.

| Path / port / variable | What |
|---|---|
| `/var/opt/memos` | SQLite database and attachments: needs a volume |
| 5230 | Web page and API (`/healthz`) |
| `MEMOS_DRIVER`, `MEMOS_DSN` | `postgres` or `mysql` and its address, instead of SQLite |
