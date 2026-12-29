# kanboard-fpm 1.2

Kanboard 1.2.60 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Works on its own with SQLite; use PostgreSQL or MariaDB for more than one replica. First login: `admin` / `admin`: change it at once.

| Path / variable | What |
|---|---|
| `/var/kanboard` | `data` (files, SQLite database) and `plugins`: needs a volume, mounted in nginx too |
| `DB_DRIVER` | `sqlite`, `postgres` or `mysql`, with `DB_HOSTNAME`, `DB_PORT`, `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD` |
| `LDAP_AUTH`, `REVERSE_PROXY_AUTH` | Login with LDAP or a proxy; OAuth2 comes as a plugin |
| `PLUGIN_INSTALLER` | `true` to install plugins from the web page |

Daily jobs (a CronJob): `php /var/www/html/cli cron`.
