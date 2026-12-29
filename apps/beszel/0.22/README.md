# beszel 0.22

Beszel 0.22.0, small monitoring page for servers and containers. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The first visit makes the administrator, so do it right after the installation. Each server you want to see runs the small Beszel agent, which is not in this image.

| Path / port / variable | What |
|---|---|
| `/beszel_data` | Database and keys: needs a volume |
| 8090 | Web page; `/api/health` |
| `APP_URL` | Public address |
| `USER_EMAIL`, `USER_PASSWORD` | First administrator, instead of the page |
