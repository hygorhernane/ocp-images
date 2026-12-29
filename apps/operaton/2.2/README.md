# operaton 2.2

Operaton 2.2.3, runs business processes drawn as diagrams (BPMN), with task lists and forms, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

For requests that go from desk to desk: permits, purchases, leave. Operaton is the community's continuation of Camunda 7. The first visit makes the administrator, so do it right after the installation. The example process and Tomcat's own pages are removed.

| Path / port / variable | What |
|---|---|
| 8080 | `/operaton/` (Cockpit, Tasklist, Admin), `/engine-rest` (API) |
| `DB_DRIVER=org.postgresql.Driver`, `DB_URL`, `DB_USERNAME`, `DB_PASSWORD` | PostgreSQL (`jdbc:postgresql://host:5432/db`). Use it for real work |
| `/var/lib/operaton` | The built-in H2 database, when PostgreSQL is not used: needs a volume |

**The API `/engine-rest` asks for no password** in the project's own package: don't put it on the Route, and allow only your own services with a NetworkPolicy.
