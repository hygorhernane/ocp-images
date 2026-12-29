# gotify 3.2

Gotify 3.2.0, push notification server with apps and a web page. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

Set the first password before the first start: Gotify's own default is `admin` / `admin`.

| Path / port / variable | What |
|---|---|
| `/app/data` | SQLite database, images and plugins: needs a volume |
| 8080 | Web page and API (`/health`) |
| `GOTIFY_DEFAULTUSER_NAME`, `GOTIFY_DEFAULTUSER_PASS` | First administrator, used only at the first start |
| `GOTIFY_DATABASE_DIALECT`, `GOTIFY_DATABASE_CONNECTION` | `postgres` or `mysql` instead of SQLite |
