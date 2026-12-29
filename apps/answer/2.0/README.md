# answer 2.0

Apache Answer 2.0.4, questions and answers for a community or a help desk. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Create the site first, as an init container with the same volume: `answer init -C /data`. With `AUTO_INSTALL=true` and the variables below it asks nothing; without them the first visitor sets up the site. After a new version: `answer upgrade -C /data`.

| Path / port / variable | What |
|---|---|
| `/data` | Settings, pictures and, with SQLite, the database: needs a volume |
| 8080 | Web page; `/healthz` |
| `DB_TYPE` | `sqlite3` (with `DB_FILE=/data/answer.db`), `postgres` or `mysql` with `DB_HOST`, `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD` |
| `SITE_NAME`, `SITE_URL`, `CONTACT_EMAIL`, `LANGUAGE` | The site; `LANGUAGE` is `en-US`, `pt-BR` and so on |
| `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` | First administrator |
| `EXTERNAL_CONTENT_DISPLAY` | `always_display` or `ask_before_display`: pictures from other sites. Needed with `AUTO_INSTALL`: if a variable is missing, `answer init` opens the setup page on 8080 and waits |
