# espocrm-fpm 10.1

EspoCRM 10.1.10 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `espocrm-setup`. It installs an empty database and runs EspoCRM's migration after a new image. The web installer is not in the image.

| Path / variable | What |
|---|---|
| `/var/espocrm` | `data` (settings, attachments, cache), `custom` and `client/custom` (your changes and extensions): needs a volume, mounted in nginx too |
| `ESPOCRM_SITE_URL` | Public address |
| `ESPOCRM_DATABASE_PLATFORM` | `Mysql` (also MariaDB) or `Postgresql`, with `ESPOCRM_DATABASE_HOST`, `_PORT`, `_NAME`, `_USER`, `_PASSWORD` |
| `ESPOCRM_ADMIN_USERNAME`, `ESPOCRM_ADMIN_PASSWORD` | First administrator |
| `ESPOCRM_LANGUAGE` | For example `pt_BR` |

Scheduled jobs: a second container with `php daemon.php`, or a CronJob with `php cron.php`.
