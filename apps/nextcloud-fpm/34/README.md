# nextcloud-fpm 34

Nextcloud 34 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5, with gmp, sockets, APCu and Redis;
no shell, the start-up script is PHP). Red Hat's hardened repository has no ImageMagick, so the optional `imagick`
module is missing: Nextcloud shows it as information only, and regular image previews use GD. FastCGI on 9000; nginx in front with [nginx-site.conf](nginx-site.conf) (Nextcloud's own rules, store
apps served from the volume). Code is read-only; config, data and app-store apps are in `/var/nextcloud`. The
container settings (`container.config.php`) are refreshed at each start from variables, each also read from
`<NAME>_FILE`:

| Variable | Use |
|---|---|
| `NEXTCLOUD_URL` | Public address (`overwrite.cli.url`) |
| `NEXTCLOUD_TRUSTED_DOMAINS` | Space-separated host names |
| `NEXTCLOUD_TRUSTED_PROXIES` | Default: private ranges |
| `REDIS_HOST`, `REDIS_PORT`, `REDIS_PASSWORD` | Redis/Valkey for cache and file locking (needed with replicas) |
| `NEXTCLOUD_MAINTENANCE_WINDOW_START` | Hour (UTC) for heavy daily jobs, default 1 |
| `NEXTCLOUD_EXTRA_CONFIG` | A PHP file that returns an array of more settings; they win over the ones above |

Install once with `php occ maintenance:install ...`, then run `php -f /var/www/html/cron.php` every 5 minutes (a
CronJob). Updates come as a new image; the web updater is off.
