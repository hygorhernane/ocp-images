# mailpit 1.35

Mailpit 1.35.1, test mail server: catches mail and shows it in a web page. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

For test environments: apps send to port 1025 and nothing leaves the cluster.

| Path / port / variable | What |
|---|---|
| `/data` | Message database (an emptyDir is enough) |
| 1025 | SMTP |
| 8025 | Web page and API (`/readyz`) |
| `MP_UI_AUTH_FILE`, `MP_MAX_MESSAGES` | Password file for the page, how many messages to keep |
