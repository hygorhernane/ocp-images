# typo3-fpm 14.3

TYPO3 14.3.14 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Create the database with the same image, as an init container or a Job: `php typo3/sysext/core/bin/typo3 setup --no-interaction` (once; it stops when the site exists). After a new version: `php typo3/sysext/core/bin/typo3 upgrade:run --no-interaction`. The back end is at `/typo3/`.

| Path / variable | What |
|---|---|
| `/var/typo3` | `fileadmin` (files), `typo3conf` (settings, extensions, site configuration), `typo3temp` (cache): needs a volume, mounted in nginx too |
| `TYPO3_DB_DRIVER` | `mysqli`, `pdoMysql` or `postgres`, with `TYPO3_DB_HOST`, `_PORT`, `_DBNAME`, `_USERNAME`, `_PASSWORD` |
| `TYPO3_SETUP_ADMIN_USERNAME`, `TYPO3_SETUP_ADMIN_EMAIL`, `TYPO3_SETUP_ADMIN_PASSWORD`, `TYPO3_PROJECT_NAME`, `TYPO3_SETUP_CREATE_SITE` | For `setup`: first administrator, name and address of the site |
| `TYPO3_TRUSTED_HOSTS` | Pattern of the public host names, for example `www\.example\.com` |
| `TYPO3_REVERSE_PROXY_IP` | `*` behind a Route: TYPO3 then believes the router's headers |

Pictures are resized with PHP's GD: the image has no ImageMagick. Extensions: upload them in the back end or copy them to `/var/typo3/typo3conf/ext`.
