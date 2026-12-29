# questdb 10.4

QuestDB 10.4.0, time series database with SQL, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Path / port / variable | What |
|---|---|
| `/var/lib/questdb` | Data and `conf/server.conf`: needs a volume |
| 9000 | Web console, REST (`/exec`), InfluxDB line protocol over HTTP |
| 8812 | PostgreSQL protocol |
| 9009, 9003 | Line protocol over TCP, health and `/metrics` |
| `QDB_PG_USER`, `QDB_PG_PASSWORD` | PostgreSQL protocol login: the default is `admin` / `quest`, change it |
| `QDB_HTTP_USER`, `QDB_HTTP_PASSWORD` | Login for the web console, which is open without them |
