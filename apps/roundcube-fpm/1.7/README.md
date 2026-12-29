# roundcube-fpm 1.7

[Roundcube Webmail](https://roundcube.net) 1.7 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no
shell, no package manager; the start-up script is PHP), from the "complete" release package. Serves FastCGI on port
9000; the generic [nginx](../../nginx/1.26) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads
the code straight from this image (image volume). The document root is `public_html/`, so the settings, SQL files and
libraries are outside it. The download is checked against the release signature
([`keys/roundcube-release.asc`](keys/roundcube-release.asc)), then pinned by checksum. The web installer is removed.

Configured by environment variables (names follow the upstream container image). Logs go to the container log and
temporary files to `/tmp`. Users' settings, contacts and identities are in the database.

| Variable | Default |
|---|---|
| `ROUNDCUBEMAIL_DB_TYPE` | `pgsql`; or `mysql`, or `sqlite` (a file in `/var/roundcube`, one replica only) |
| `ROUNDCUBEMAIL_DB_HOST`, `_PORT`, `_NAME`, `_USER`, `_PASSWORD` | `postgresql`, default port, `roundcube`, `roundcube`, empty |
| `ROUNDCUBEMAIL_DEFAULT_HOST` | `tls://imap:143`; `ssl://host:993` for implicit TLS |
| `ROUNDCUBEMAIL_SMTP_SERVER` | `tls://smtp:587`; signs in with the user's IMAP login unless `ROUNDCUBEMAIL_SMTP_AUTH=false` |
| `ROUNDCUBEMAIL_SKIP_TLS_VERIFY` | `false`; `true` only for test servers with self-signed certificates |
| `ROUNDCUBEMAIL_DES_KEY` | 24 characters; set it, the same on every replica. Unset: one is made in `/var/roundcube` |
| `ROUNDCUBEMAIL_PLUGINS` | `archive,zipdownload` |
| `ROUNDCUBEMAIL_SKIN`, `ROUNDCUBEMAIL_LANGUAGE`, `ROUNDCUBEMAIL_PRODUCT_NAME` | `elastic`, `en_US`, `Roundcube Webmail` |
| `ROUNDCUBEMAIL_UPLOAD_MAX_FILESIZE` | `25M` |
| `ROUNDCUBEMAIL_USE_HTTPS`, `ROUNDCUBEMAIL_TRUSTED_PROXIES` | `false`, empty |

Every variable can also be read from a file: set `NAME_FILE`. More settings go in
`/etc/roundcube/config.local.inc.php` (mount it from a ConfigMap).

## Database

`roundcube-db init` creates the schema in an empty database. `roundcube-db update` upgrades it after a new image.
Both run Roundcube's own scripts, and both fit as Jobs.

## Try it with podman

```sh
podman pod create --name rc -p 8080:8080
podman run -d --pod rc --name db -e POSTGRESQL_USER=rc -e POSTGRESQL_PASSWORD=rc -e POSTGRESQL_DATABASE=rc \
  quay.io/fedora/postgresql-18
ENV="-e ROUNDCUBEMAIL_DB_HOST=127.0.0.1 -e ROUNDCUBEMAIL_DB_NAME=rc -e ROUNDCUBEMAIL_DB_USER=rc \
  -e ROUNDCUBEMAIL_DB_PASSWORD=rc -e ROUNDCUBEMAIL_DEFAULT_HOST=ssl://imap.example.com:993 \
  -e ROUNDCUBEMAIL_SMTP_SERVER=tls://smtp.example.com:587 -e ROUNDCUBEMAIL_DES_KEY=$(head -c12 /dev/urandom | xxd -p)"
podman run --rm --pod rc $ENV quay.io/hygorhernane/roundcube-fpm:1.7 roundcube-db init
podman run -d --pod rc $ENV quay.io/hygorhernane/roundcube-fpm:1.7
podman run -d --pod rc --mount type=image,source=quay.io/hygorhernane/roundcube-fpm:1.7,destination=/app \
  -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

The nginx site runs only `index.php` and `static.php` (skins, plugins and program files go through it), and refuses
everything else ending in `.php`. Roundcube pairs with the [postfix](../../postfix/3.11) image for sending mail.
