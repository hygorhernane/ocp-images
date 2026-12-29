# vikunja 2.9

Vikunja 2.9.1, tasks and projects: lists, boards, Gantt charts. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The database is created and updated at each start.

| Path / port / variable | What |
|---|---|
| `/data` | SQLite database and attachments: needs a volume |
| 3456 | Web page and API (`/health`) |
| `VIKUNJA_SERVICE_SECRET` | Signs the sessions: set it, or everybody is signed out at each restart |
| `VIKUNJA_SERVICE_PUBLICURL` | Public address |
| `VIKUNJA_DATABASE_TYPE`, `_HOST`, `_USER`, `_PASSWORD`, `_DATABASE` | `postgres` or `mysql` instead of SQLite |
| `VIKUNJA_SERVICE_ENABLEREGISTRATION` | `false` closes the sign-up; then `vikunja user create` makes accounts |
