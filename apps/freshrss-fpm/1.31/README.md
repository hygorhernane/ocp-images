# freshrss-fpm 1.31

FreshRSS 1.31.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Set it up in the browser, or with the same image: `php cli/do-install.php --default-user admin --db-type pgsql --db-host db --db-user ... --db-password ... --db-base ...`, then `php cli/create-user.php --user admin --password ...`.

| Path / variable | What |
|---|---|
| `/var/freshrss` | `data` (settings, SQLite databases) and `extensions`: needs a volume |
| `TRUSTED_PROXY` | Network of the router, for the visitors' addresses |

Fetch the feeds with a CronJob on the same volume: `php app/actualize_script.php`. Phone apps use `/api/greader.php`.
