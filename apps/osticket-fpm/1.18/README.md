# osticket-fpm 1.18

osTicket 1.18.5 on our hardened PHP-FPM 8.4: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create the database with the same image, as an init container or a Job: `osticket-setup`. It does nothing when the database exists; after a new version the administrator's next login offers the update. PHP 8.4, the newest that osTicket 1.18 supports. No volume: attachments and sessions are kept in the database.

| Variable | What |
|---|---|
| `OSTICKET_DB_HOST` (`host` or `host:port`), `_NAME`, `_USER`, `_PASSWORD`, `_PREFIX` (`ost_`) | MySQL or MariaDB |
| `OSTICKET_SECRET_SALT` | Long random string: it encrypts passwords of mailboxes, so it must never change |
| `OSTICKET_ADMIN_EMAIL` | Gets the error messages |
| `OSTICKET_URL`, `OSTICKET_TITLE`, `OSTICKET_EMAIL` | For `osticket-setup`: public address, name and mail address of the service desk |
| `OSTICKET_ADMIN_USER`, `OSTICKET_ADMIN_PASSWORD`, `OSTICKET_ADMIN_FIRSTNAME`, `OSTICKET_ADMIN_LASTNAME` | First administrator (the name `admin` is not allowed) |
| `OSTICKET_TRUSTED_PROXIES` | `*` or the router's network, for the visitors' addresses |

Fetching mail and other regular work: a CronJob with `php /var/www/html/api/cron.php`. Staff sign in at `/scp/`.
