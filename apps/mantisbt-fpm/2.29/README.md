# mantisbt-fpm 2.29

MantisBT 2.29.0 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `php admin/upgrade_unattended.php`. First login: `administrator` / `root`: change it at once. No volume: attachments are kept in the database.

| Variable | What |
|---|---|
| `MANTIS_DB_TYPE` | `mysqli` or `pgsql`, with `MANTIS_DB_HOST` (`host` or `host:port`), `_NAME`, `_USER`, `_PASSWORD` |
| `MANTIS_CRYPTO_MASTER_SALT` | Random string of 16 characters or more: it must never change |
| `MANTIS_PATH` | Public address, with a slash at the end |
| `MANTIS_SMTP_HOST`, `_PORT`, `_USER`, `_PASSWORD`, `_SECURE`; `MANTIS_FROM_EMAIL` | Mail |
| `MANTIS_ALLOW_SIGNUP` | `false` by default |
| `/var/www/html/config/config_local.php` | Other settings: mount a file with `$g_...` lines |
