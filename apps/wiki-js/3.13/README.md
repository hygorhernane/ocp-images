# wiki-js 3.13

Wiki.js 3.13.0, a wiki with page editor, rights and search, on Red Hat's hardened Node.js 26. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Needs PostgreSQL 16 or later; pages, users and files are all in it.

| Path / port / variable | What |
|---|---|
| `/var/lib/wiki` | Temporary copies: an emptyDir is enough |
| 3000 | Web page; `/_live`, `/_ready` |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASS`, `DB_NAME`, `DB_SCHEMA`, `DB_SSL` | PostgreSQL |
| `ADMIN_EMAIL`, `ADMIN_PASS` | The administrator made at the first start. **Set both**: otherwise it is `admin@example.com` with a password everybody knows |
| `WIKI_LOG_LEVEL`, `WIKI_OFFLINE` | `info`; `true` when the cluster has no internet |
| `/etc/wiki/config.yml` | A mounted file replaces the one made from the variables |
