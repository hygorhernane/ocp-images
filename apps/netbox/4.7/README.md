# netbox 4.7

NetBox 4.7.8 from the project's release (checked source, its own pinned requirements) on Red Hat's hardened Python 3.13. No shell; runs as any UID with a read-only root (`/tmp` must be writable).

The same image runs three things:

- database setup, as an init container or a Job: `python /opt/netbox/netbox/manage.py migrate --no-input`
- the web page: the default command, on 8080 (`/login/`)
- background jobs, one more Deployment: `python /opt/netbox/netbox/manage.py rqworker high default low`

First administrator: `python /opt/netbox/netbox/manage.py createsuperuser --no-input` with `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL` and `DJANGO_SUPERUSER_PASSWORD`.

| Path / variable | What |
|---|---|
| `/var/lib/netbox` | `media`, `reports`, `scripts`: needs a volume |
| `SECRET_KEY` | 50 characters or more, the same in every pod |
| `API_TOKEN_PEPPER` | 50 characters or more: protects the API tokens |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | PostgreSQL |
| `REDIS_HOST`, `REDIS_PORT`, `REDIS_PASSWORD`, `REDIS_SSL` | Valkey or Redis |
| `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` | Names and `https://` addresses of the Route, separated by commas |
| `/etc/netbox/extra.py` | More settings, mounted: plugins, LDAP, OIDC |
