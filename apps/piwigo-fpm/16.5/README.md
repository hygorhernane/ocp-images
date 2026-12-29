# piwigo-fpm 16.5

Piwigo 16.5.0 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

For the press office, the museum or the city's history. Run `piwigo-setup` with the same image and volume as an init container or a Job: it makes the tables and the administrator. After a new version, the administrator opens `/upgrade.php`.

| Path / variable | What |
|---|---|
| `/var/piwigo` | Photos, settings, plugins: needs a volume, mounted in nginx too |
| `DB_HOST`, `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB, for `piwigo-setup` |
| `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `SITE_LANGUAGE` | For `piwigo-setup`; `pt_BR`, `en_UK`, ... |

Smaller pictures are made with GD; ImageMagick isn't in the image. The project publishes no checksum: the SHA-256 pinned here is of the file on its site.
