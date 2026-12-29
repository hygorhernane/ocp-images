# superset 6.1

Apache Superset 6.1.0 (data exploration and dashboards) on Red Hat's hardened Python 3.12 (Red Hat Hardened Images).
Superset 6.1 supports Python 3.10 to 3.12.
- **Source:** the PyPI release, which includes the built web front end, with Superset's own lock file
  (`requirements/base.txt` at the release tag) as constraints. The file is kept in the image at
  `/opt/superset-venv/constraints.txt`.
- **Database drivers:** PostgreSQL (`psycopg2`). Add others (Trino, MySQL, ClickHouse...) in an image built on this
  one.
- No shell, no package manager; runs as any UID with a read-only root. Served by gunicorn on port 8088.

## Configuration

Read from environment variables by [rootfs/etc/superset/superset_config.py](rootfs/etc/superset/superset_config.py);
any variable can also be given as `NAME_FILE` (the path of a mounted Secret):

| Variable | What |
|---|---|
| `SUPERSET_SECRET_KEY` | Required. Signs sessions; the same on every replica |
| `SUPERSET_DATABASE_URI` | Metadata database, e.g. `postgresql+psycopg2://superset:...@superset-db:5432/superset` |
| `SUPERSET_REDIS_URL` | Optional Valkey or Redis: caches, and Celery for async queries |
| `SUPERSET_COOKIE_SECURE` | `true` by default (behind an HTTPS Route) |

Mount your own `superset_config.py` for anything else (SSO, feature flags).

First install, as a Job: `superset db upgrade`, `superset fab create-admin ...`, `superset init`. The image has no
shell, so run the three as separate commands or from a short Python script.

## Build

```
hack/build.sh apps/superset/6.1
```

Tested on this machine and on OpenShift (PostgreSQL 18, Valkey, 2 web replicas behind an edge Route,
`restricted-v2`): API login, a database connection, a SQL Lab query, a dataset, a chart, the chart's data served
from the Valkey cache on the second call, and reads across both replicas.
