# projectsend-fpm 2.10

ProjectSend 2.10.0 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Files stay on your own server, and you see who downloaded what. Run `projectsend-setup` with the same image as an init container or a Job: it makes or updates the tables and the first administrator.

| Path / variable | What |
|---|---|
| `/var/projectsend` | The files and the sessions: needs a volume, mounted in nginx too |
| `APP_KEY` | `base64:` and 32 random bytes: keep it, it encrypts data |
| `APP_URL`, `TRUSTED_PROXIES=*` | Public address and the Route in front |
| `DB_CONNECTION=mysql`, `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
| `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` | For `projectsend-setup` |
| `MAIL_HOST`, `MAIL_PORT`, `MAIL_FROM_ADDRESS` | Mail server |

A second container of the same image sends the e-mails and packs the downloads: `php artisan queue:work --queue=default,zips --tries=3`. A CronJob every minute: `php artisan schedule:run`.
