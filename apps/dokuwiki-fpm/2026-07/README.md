# dokuwiki-fpm 2026-07

DokuWiki 2026-07-14d on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

No database. Open `/install.php` once to create the administrator; it refuses to run again after that.

| Path | What |
|---|---|
| `/var/dokuwiki` | `data` (pages, media), `conf` (settings, users), `lib/plugins`, `lib/tpl`: needs a volume, mounted in nginx too |

DokuWiki's own plugins and templates are refreshed from the image at every start; the ones you install stay.
