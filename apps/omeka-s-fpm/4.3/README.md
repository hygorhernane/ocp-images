# omeka-s-fpm 4.3

Omeka S 4.3.0 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

The first visit creates the tables and the administrator. After a new version, the administrator's next visit offers the database update.

| Path / variable | What |
|---|---|
| `/var/omeka-s` | `files` (the collection), `modules`, `themes`, `logs`: needs a volume, mounted in nginx too |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | MySQL or MariaDB |
| `/usr/share/omeka-s/local.config.php` | Other settings: mount your own file. The image's file makes thumbnails with PHP's GD (pictures only, no PDF pages) and runs long jobs inside the request, because the image has no shell |

Modules: unpack them into `/var/omeka-s/modules`.
