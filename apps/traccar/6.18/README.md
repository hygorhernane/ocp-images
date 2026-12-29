# traccar 6.18

Traccar 6.18.1, shows where vehicles are, from more than 200 kinds of GPS trackers, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

For school buses, ambulances and service cars. The first account made on the page is the administrator, so do it right after the installation.

| Path / port / variable | What |
|---|---|
| `/var/lib/traccar` | The built-in H2 database and pictures: needs a volume |
| 8082 | Web page and API; `/api/health` |
| 5000 to 5260 (TCP and UDP) | The trackers: each kind has its own port. Put only those you use in a LoadBalancer Service |
| `DATABASE_DRIVER=org.postgresql.Driver`, `DATABASE_URL`, `DATABASE_USER`, `DATABASE_PASSWORD` | PostgreSQL (`jdbc:postgresql://host:5432/db`); also MySQL |
| `/etc/traccar/traccar.xml` | Settings. Any of them can also be a variable: `web.url` is `WEB_URL` |
