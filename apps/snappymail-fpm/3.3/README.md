# snappymail-fpm 3.3

SnappyMail 3.3.3 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

It reads the mail of any IMAP server; it isn't a mail server itself. Run `snappymail-setup` with the same image and volume as an init container: it sets the password of the administrator. The administration is at `/?admin`: the mail servers are entered there.

| Path / variable | What |
|---|---|
| `/var/snappymail` | Settings, address books, cache: needs a volume |
| `ADMIN_PASSWORD` | For `snappymail-setup`; the login is `admin` |
