# firefly-iii-fpm 6.7

Firefly III 6.7.25 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `php artisan migrate --seed --force`, then `php artisan firefly-iii:upgrade-database` and `php artisan firefly-iii:laravel-passport-keys`. The first account registered is the owner.

| Path / variable | What |
|---|---|
| `/var/firefly-iii` | Attachments, sessions, cache: needs a volume |
| `APP_KEY` | `base64:` and 32 random bytes: keep it, it encrypts data |
| `APP_URL`, `TRUSTED_PROXIES=**` | Public address and the Route in front |
| `DB_CONNECTION` | `pgsql` or `mysql`, with `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` |
| `STATIC_CRON_TOKEN` | 32 characters; a CronJob calls `/api/v1/cron/<token>` once a day |
| `CACHE_STORE`, `SESSION_DRIVER` = `redis`, `REDIS_HOST` | Needed for more than one replica |
