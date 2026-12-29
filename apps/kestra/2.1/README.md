# kestra 2.1

Kestra 2.1.3, runs and watches planned jobs and data flows, written as YAML, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Needs PostgreSQL. This is the core: flows, planned starts, HTTP calls, files and errors. Other plugins (databases, scripts, clouds) are jars for `/opt/kestra/plugins`, in an image of your own.

| Path / port / variable | What |
|---|---|
| `/etc/kestra/application.yml` | Settings; it reads the variables below |
| `/var/kestra` | Files of the runs: needs a volume, or S3 with its plugin |
| 8080, 8081 | Web page and API, `/health` and `/prometheus` |
| `DB_URL`, `DB_USERNAME`, `DB_PASSWORD` | `jdbc:postgresql://host:5432/db` |
| `KESTRA_ADMIN_EMAIL`, `KESTRA_ADMIN_PASSWORD` | The account of the page (8 characters or more, with a capital letter and a number) |
