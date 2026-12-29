# bookstack-fpm 26.12

BookStack 26.12.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `php artisan migrate --force`. First login: `admin@admin.com` / `password`: change it at once.

| Path / variable | What |
|---|---|
| `/var/bookstack` | `uploads` (images), `storage` (attachments, sessions, cache), `themes`: needs a volume, mounted in nginx too |
| `APP_KEY` | `base64:` and 32 random bytes: keep it, it encrypts data |
| `APP_URL` | Public address, with `https://` |
| `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
| `APP_PROXIES` | `*` behind a Route |
| `CACHE_DRIVER`, `SESSION_DRIVER` = `redis`, `REDIS_SERVERS` | Needed for more than one replica |
| `AUTH_METHOD` | `standard`, `ldap`, `saml2` or `oidc` |
