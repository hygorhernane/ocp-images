# ojs-fpm 3.5

Open Journal Systems 3.5.0-7 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Install it with the same image: `php tools/install.php` asks its questions on the terminal and takes about 2 minutes. The browser's installer does the same, but it needs as long, and an OpenShift Route stops waiting after 30 seconds unless you set `haproxy.router.openshift.io/timeout`. After a new version: `php tools/upgrade.php upgrade`.

| Path / variable | What |
|---|---|
| `/var/ojs` | `files` (submissions), `public` (pictures of the journals), `config.inc.php`, `cache`: needs a volume, mounted in nginx too |
| `OJS_BASE_URL` | Public address, without a slash at the end |
| `OJS_DB_DRIVER` | `mysqli` or `postgres9`, with `OJS_DB_HOST`, `_PORT`, `_NAME`, `_USERNAME`, `_PASSWORD` |
| `OJS_APP_KEY` | `base64:` and 32 random bytes: keep it (the installer makes one when it is empty) |
| `OJS_MAIL_DRIVER=smtp` | With `OJS_SMTP_SERVER`, `_PORT`, `_AUTH` (`tls`), `_USERNAME`, `_PASSWORD` |
| `OJS_TRUST_X_FORWARDED_FOR` | `On` behind a Route, for the visitors' addresses |
| `OJS_JOB_RUNNER`, `OJS_TASK_RUNNER` | `Off` when a CronJob does the work: `php lib/pkp/tools/scheduler.php run` and `php lib/pkp/tools/jobs.php run --once` |

Other settings: edit `config.inc.php` on the volume. Plugins cannot be installed from the web page, because the code is read-only: add them in an image of your own.
