# kimai-fpm 2.78

Kimai 2.78.0 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create or update the database with the same image, as an init container or a Job: `php bin/console kimai:install --no-interaction`. First account: `php bin/console kimai:user:create ana ana@example.com ROLE_SUPER_ADMIN <password>`.

| Path / variable | What |
|---|---|
| `/var/kimai` | `data` (attachments, invoices), `plugins`, `invoices`, `export` (your templates), `cache`: needs a volume |
| `DATABASE_URL` | `mysql://user:password@host/kimai?charset=utf8mb4&serverVersion=11.8.5-MariaDB` |
| `APP_SECRET` | Random string: keep it |
| `TRUSTED_PROXIES` | `REMOTE_ADDR` behind a Route |
| `MAILER_URL`, `MAILER_FROM` | `smtp://host:25` and the sender |

LDAP and SAML: mount `config/packages/local.yaml`. Plugins: copy them to `/var/kimai/plugins` and run `php bin/console kimai:reload --no-interaction`.
