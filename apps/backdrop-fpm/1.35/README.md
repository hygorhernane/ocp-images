# backdrop-fpm 1.35

Backdrop CMS 1.35.2 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

The way out for a Drupal 7 website that would be too much work to move to a new Drupal: it can update a Drupal 7 database. Run `backdrop-setup` with the same image and volume as an init container or a Job. After a new version, the administrator opens `/core/update.php`.

| Path / variable | What |
|---|---|
| `/var/backdrop` | `files`, `config`, your `modules`, `themes`, `layouts`: needs a volume, mounted in nginx too |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
| `HASH_SALT` | Long random text: needed |
| `TRUSTED_HOSTS` | The website's names, with commas |
| `SITE_NAME`, `SITE_LANGUAGE`, `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` | For `backdrop-setup` |

A CronJob calls `/core/cron.php?cron_key=...` (the address is on the status page).
