# pgadmin4 9.20

pgAdmin 9.20 from PyPI (checked against its checksum) on Red Hat's hardened Python 3.13, with the PostgreSQL 18 client programs for backup and restore. No shell; runs as any UID with a read-only root (`/tmp` must be writable).

| Path / port / variable | What |
|---|---|
| `/var/lib/pgadmin` | Accounts, saved servers, sessions: needs a volume |
| 8080 | Web page (`/misc/ping`) |
| `PGADMIN_DEFAULT_EMAIL`, `PGADMIN_DEFAULT_PASSWORD` (or `..._PASSWORD_FILE`) | First administrator, used only at the first start |
| `PGADMIN_CONFIG_<NAME>` | Any setting of `config.py`, as a Python value: `PGADMIN_CONFIG_AUTHENTICATION_SOURCES="['oauth2','internal']"` |
| `PGADMIN_SERVER_JSON_FILE` | List of servers to load at the first start |

Run one replica: pgAdmin keeps connections in its memory.
