# woodpecker-server 3.21

Woodpecker server 3.21.0, continuous integration for Forgejo, Gitea, GitHub and GitLab. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The web page and the queue. The builds run in agents (`woodpecker-agent`).

| Path / port / variable | What |
|---|---|
| `/var/lib/woodpecker` | SQLite database: needs a volume. `WOODPECKER_DATABASE_DRIVER=postgres` for a real one |
| 8000, 9000 | Web page (`/healthz`), agents |
| `WOODPECKER_HOST` | Public address |
| `WOODPECKER_FORGEJO=true`, `WOODPECKER_FORGEJO_URL`, `_CLIENT`, `_SECRET` | The Git server and its OAuth2 application (also `GITEA`, `GITHUB`, `GITLAB`) |
| `WOODPECKER_AGENT_SECRET` or `_FILE` | The same random string in the server and the agents |
| `WOODPECKER_OPEN`, `WOODPECKER_ADMIN` | Who may sign in, who administers |
