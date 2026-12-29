# leantime-fpm 3.19

Leantime 3.19.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create the database with the same image, as an init container or a Job: `php bin/leantime db:migrate --email ana@example.com --password <password> --company-name "City hall" --first-name Ana --last-name Souza --no-interaction`; the same command updates it after a new version.

| Path / variable | What |
|---|---|
| `/var/leantime` | `userfiles`, `public/userfiles`, `plugins`, `storage` (sessions, cache, logs): needs a volume, mounted in nginx too |
| `LEAN_APP_URL` | Public address |
| `LEAN_DB_HOST`, `LEAN_DB_PORT`, `LEAN_DB_DATABASE`, `LEAN_DB_USER`, `LEAN_DB_PASSWORD` | MySQL or MariaDB |
| `LEAN_SESSION_PASSWORD` | Long random string: keep it |
| `LEAN_EMAIL_USE_SMTP`, `LEAN_EMAIL_SMTP_HOSTS`, `LEAN_EMAIL_RETURN` | Mail |
| `LEAN_LDAP_...`, `LEAN_OIDC_...` | Sign-in with LDAP or OpenID Connect |
| `LEAN_USE_REDIS=true`, `LEAN_REDIS_URL` | Valkey or Redis: needed for more than one replica |

The daily usage report to the project is off (`LEAN_ALLOW_TELEMETRY=false`).
