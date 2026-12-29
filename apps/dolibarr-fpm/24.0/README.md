# dolibarr-fpm 24.0

Dolibarr 24.0.4 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `dolibarr-setup`. It installs an empty database (administrator from `DOLI_ADMIN_LOGIN`, `DOLI_ADMIN_PASSWORD`) and updates an older one. The web installer is closed.

| Path / variable | What |
|---|---|
| `/var/dolibarr` | `documents` (invoices, attachments) and `custom` (modules you add): needs a volume |
| `DOLI_URL_ROOT` | Public address, without a slash at the end |
| `DOLI_DB_TYPE` | `mysqli` (MySQL, MariaDB) or `pgsql`, with `DOLI_DB_HOST`, `DOLI_DB_HOST_PORT`, `DOLI_DB_NAME`, `DOLI_DB_USER`, `DOLI_DB_PASSWORD` |
| `DOLI_INSTANCE_UNIQUE_ID` | Long random string: it encrypts data, so it must never change |
| `DOLI_AUTH` | `dolibarr`, `ldap` or `openid_connect`; LDAP with `DOLI_LDAP_HOST`, `_PORT`, `_DN`, `_LOGIN_ATTRIBUTE`, `_BIND_DN`, `_BIND_PASS` |

Scheduled jobs (a CronJob): `php /usr/share/dolibarr/scripts/cron/cron_run_jobs.php <key> <login>`; switch the module on first.
