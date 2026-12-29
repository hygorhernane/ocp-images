# metabase 0.66

Metabase 0.66.3, dashboards and questions over your databases, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The open-source edition. The first start takes about a minute.

| Path / port / variable | What |
|---|---|
| 3000 | Web page (`/api/health`) |
| `MB_DB_TYPE=postgres`, `MB_DB_HOST`, `MB_DB_PORT`, `MB_DB_DBNAME`, `MB_DB_USER`, `MB_DB_PASS` | Metabase's own database: use PostgreSQL for anything but a trial |
| `/data` | The built-in database, for a trial only |
| `/plugins` | Database drivers, unpacked at start (an emptyDir is enough); add your own there |
| `MB_ENCRYPTION_SECRET_KEY` | Encrypts the saved passwords of your databases: set it before the first start |
