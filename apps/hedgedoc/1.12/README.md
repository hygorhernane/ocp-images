# hedgedoc 1.12

HedgeDoc 1.12.3, Markdown notes that several people write together, on Red Hat's hardened Node.js 24. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Path / port / variable | What |
|---|---|
| `/var/lib/hedgedoc` | Uploaded pictures: needs a volume, or use S3 |
| 3000 | Web page; `/status`, `/metrics` |
| `CMD_DB_URL` | `postgres://user:password@host:5432/db`; also MariaDB and MySQL |
| `CMD_SESSION_SECRET` | Long random text, the same at every start |
| `CMD_DOMAIN`, `CMD_PROTOCOL_USESSL`, `CMD_URL_ADDPORT` | `notes.example.com`, `true`, `false` behind a Route |
| `CMD_ALLOW_ANONYMOUS`, `CMD_ALLOW_EMAIL_REGISTER` | `false` closes the site to people without an account, and sign-up |
| `CMD_OAUTH2_…`, `CMD_LDAP_…`, `CMD_SAML_…` | Sign-in with Keycloak, LDAP or SAML |

Run one pod: people who write the same note must be on the same one. The tables are made at the start.
