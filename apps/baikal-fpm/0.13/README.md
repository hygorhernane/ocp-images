# baikal-fpm 0.13

Baïkal 0.13.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Works on its own with SQLite. Run `baikal-setup` with the same image and volume as an init container: it writes the settings and the password of `admin`. The people are made at `/admin/`; their phones use `/dav.php/`.

| Path / variable | What |
|---|---|
| `/var/baikal` | Settings and the SQLite database: needs a volume |
| `ADMIN_PASSWORD`, `TZ_NAME` | For `baikal-setup`; time zone, for example `America/Sao_Paulo` |
| `DAV_AUTH` | `Basic` (in the image, for a Route with TLS) or `Digest` |

One replica with SQLite. For MySQL or PostgreSQL write `/var/baikal/config/baikal.yaml` yourself.
