# datasette 0.65

Datasette 0.65.7, publishes tables as web pages and as an API, on Red Hat's hardened Python 3.13. It's the project's own package, checked against its checksum; the other packages have fixed versions. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

For open data: put SQLite files in `/data` and people can read, filter and download the tables, or ask with SQL. Nobody can change the data through it.

| Path / port / variable | What |
|---|---|
| `/data` | `*.db` files; `metadata.json` (titles, licences), `settings.json`, `templates/`, `plugins/`, `static/` |
| 8080 | Web page and API (`/<database>/<table>.json`, `.csv`); `/-/versions.json` for the probes |
| `DATASETTE_SECRET` | Long random text: signs the cookies. Without it every restart makes a new one |

With `"default_allow_sql": "off"` in `settings.json` people can only use the pages, not write their own questions in SQL. The files come from `sqlite-utils` or any other program that writes SQLite.
