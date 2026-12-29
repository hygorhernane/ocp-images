# grav-fpm 2.2

Grav 2.2.48 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Pages are text files on the volume. The first visit to `/admin` makes the administrator, so do it right after the installation, or run `bin/plugin login newuser --user ana --email ana@example.com --password ... --permissions b --fullname Ana --title Admin` with `php` in the pod.

| Path | What |
|---|---|
| `/var/grav` | `user` (pages, accounts, themes, plugins), `images`, `backup`, `logs`: needs a volume, mounted in nginx too |

Grav itself is updated with a new image, not from its page. Plugins and themes live on the volume: `php bin/gpm update`.
