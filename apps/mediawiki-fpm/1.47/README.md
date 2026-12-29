# mediawiki-fpm 1.47

[MediaWiki](https://www.mediawiki.org) 1.47 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no
shell, no package manager; the start-up script is PHP), with the extensions and skins of the release tarball
(VisualEditor, DiscussionTools, Scribunto, Cite, Math, CheckUser and the rest). Serves FastCGI on port 9000; the
generic [nginx](../../nginx/1.26) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads the code
straight from this image (image volume). The download is checked against the release signature
([`keys/mediawiki-release.asc`](keys/mediawiki-release.asc)), then pinned by checksum.

The code is read-only. `LocalSettings.php`, uploads (`images/`) and the cache live in `/var/mediawiki` (a volume);
`MW_CONFIG_FILE` points MediaWiki at its settings there. Back it up, with the database.

## Install

`mediawiki-install` runs MediaWiki's own installer into an existing database (MySQL or MariaDB, or PostgreSQL),
writes `LocalSettings.php` into the volume and adds the container settings to it
([`container-settings.php`](rootfs/usr/share/mediawiki/container-settings.php): uploads and cache in the volume,
short `/wiki/Page` addresses, the router's headers).

| Variable | Default |
|---|---|
| `MEDIAWIKI_SERVER` | required: the address people use, for example `https://wiki.example.com` |
| `MEDIAWIKI_DB_TYPE` | `mysql` (or `postgres`) |
| `MEDIAWIKI_DB_HOST`, `MEDIAWIKI_DB_PORT`, `MEDIAWIKI_DB_NAME`, `MEDIAWIKI_DB_USER`, `MEDIAWIKI_DB_PASSWORD` | by type, default port, `mediawiki`, `mediawiki`, required |
| `MEDIAWIKI_SITE_NAME`, `MEDIAWIKI_ADMIN_USER`, `MEDIAWIKI_LANG` | `Wiki`, `Admin`, `en` |
| `MEDIAWIKI_ADMIN_PASSWORD` | required |
| `MEDIAWIKI_ENABLE_UPLOADS` | `true` (read on every request) |

Every variable can also be read from a file: set `NAME_FILE`. More settings go in `LocalSettings.php` or in
`/var/mediawiki/settings.local.php`, which the container settings include.

`mediawiki-maint` runs any maintenance script: `mediawiki-maint runJobs` (run it on a schedule, or keep
`$wgJobRunRate` above 0), `mediawiki-maint createAndPromote`, and after an image upgrade
`mediawiki-maint update --quick --skip-external-dependencies` (the release ships its own `vendor/` folder, which
Composer's check doesn't recognise).

## Try it with podman

```sh
podman pod create --name wiki -p 8080:8080
podman run -d --pod wiki --name db -e MYSQL_USER=wiki -e MYSQL_PASSWORD=wiki -e MYSQL_DATABASE=wiki \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
podman run --rm --pod wiki -v wiki:/var/mediawiki -e MEDIAWIKI_DB_HOST=127.0.0.1 -e MEDIAWIKI_DB_NAME=wiki \
  -e MEDIAWIKI_DB_USER=wiki -e MEDIAWIKI_DB_PASSWORD=wiki -e MEDIAWIKI_SERVER=http://localhost:8080 \
  -e MEDIAWIKI_ADMIN_PASSWORD=change-me-please quay.io/hygorhernane/mediawiki-fpm:1.47 mediawiki-install
podman run -d --pod wiki -v wiki:/var/mediawiki quay.io/hygorhernane/mediawiki-fpm:1.47
podman run -d --pod wiki --mount type=image,source=quay.io/hygorhernane/mediawiki-fpm:1.47,destination=/app \
  -v wiki:/var/mediawiki:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

No ImageMagick or shell in the image: thumbnails are made with PHP's GD (PNG, JPEG, GIF, WebP). Features that call
external programs, such as the PdfHandler and SyntaxHighlight extensions, need a site image that adds them.

The nginx site runs only MediaWiki's entry points and refuses `LocalSettings.php`, the PHP libraries, maintenance
scripts, the cache and deleted or temporary uploads.
