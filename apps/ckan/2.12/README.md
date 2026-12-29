# ckan 2.12

[CKAN](https://ckan.org) 2.12.2, the open data portal, on UBI 10 minimal with Python 3.12, served by uWSGI on port
5000. CKAN's wheel from PyPI (SHA-256 pinned) with the exact dependency versions of its release; the installed set is
in `/opt/ckan/requirements.lock`. Uploads go to `/var/lib/ckan` (a volume). Any UID, no capabilities, read-only root.

Needs PostgreSQL, [Solr](../../solr/9.11) with CKAN's schema (shipped here at `/opt/ckan/solr/schema.xml`) and Redis
or [Valkey](../../valkey/9.2).

| Variable | Use |
|---|---|
| `CKAN_SQLALCHEMY_URL` | `postgresql://user:pass@host/db` |
| `CKAN_SOLR_URL` | `http://solr:8983/solr/ckan` |
| `CKAN_REDIS_URL` | `redis://:pass@valkey:6379/0` |
| `CKAN_SITE_URL` | Public address |
| `CKAN_SECRET_KEY` | Required; secret for sessions and API tokens |
| `CKAN_PLUGINS` | `ckan.plugins` (default `activity`) |
| `CKAN_SITE_TITLE`, `CKAN_LOCALE_DEFAULT` | Site title, default language (e.g. `pt_BR`) |
| `CKAN_CONFIG_EXTRA` | Any other `option = value` lines |
| `CKAN_SMTP_*`, `CKAN_DATASTORE_*_URL`, `CKAN_MAX_UPLOAD_SIZE_MB` | CKAN's own variables |

`*_FILE` versions read the value from a file (Secrets). Commands starting with `ckan` get the config added:

```sh
ckan db init && ckan db upgrade -p activity      # first install (a Job)
ckan user add admin email=admin@example.org password=...
ckan sysadmin add admin
```
