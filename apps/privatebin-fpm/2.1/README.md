# privatebin-fpm 2.1

PrivateBin 2.1.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Settings are in `/usr/share/privatebin/conf/conf.php`: mount your own `conf.php` in another folder and set `CONFIG_PATH` to that folder. For more than one replica use a database or S3 there (`[model]`).

| Path / variable | What |
|---|---|
| `/var/privatebin` | The encrypted pastes: needs a volume |
| `CONFIG_PATH` | Folder with your `conf.php` |

The browser encrypts only over HTTPS: use an edge Route.
