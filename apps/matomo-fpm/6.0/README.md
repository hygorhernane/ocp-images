# matomo-fpm 6.0

[Matomo](https://matomo.org) 6.0 web analytics on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5;
no shell, no package manager; the start-up script is PHP). Serves FastCGI on port 9000; the generic
[nginx](../../nginx/1.26) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads the code straight
from this image (image volume). The download is checked against Matomo's release signature
([`keys/matomo-release.asc`](keys/matomo-release.asc)), then pinned by checksum.

The code is read-only. Matomo's own `bootstrap.php` hook sets its user path to `/var/matomo` (a volume), which holds
`config/config.ini.php` and `tmp/`; `misc/user` (uploaded logos) is a link into the volume too. Back it up, with the
database (MySQL or MariaDB).

| Variable | Default |
|---|---|
| `MATOMO_DATA_DIR` | `/var/matomo` |

## Install

Matomo has no command-line installer: open the site and follow the steps (database, super user, first website).
They write `config/config.ini.php` in the volume.

## Archiving

For anything but a small site, turn off browser-triggered archiving (General settings) and run the archiver on a
schedule, for example as a CronJob:

```sh
matomo-console core:archive --url=http://<matomo web service>:8080/
```

The image has no shell, so the archiver can't start its own subprocesses. It sends each archiving job to the web
service as an HTTP request instead (PHP's shell functions are switched off), which is why `--url` must point at that service from inside the cluster.

`matomo-console` runs any Matomo console command: `matomo-console config:set`, `matomo-console diagnostics:run`.

## Try it with podman

```sh
podman pod create --name matomo -p 8080:8080
podman run -d --pod matomo --name db -e MYSQL_USER=matomo -e MYSQL_PASSWORD=matomo -e MYSQL_DATABASE=matomo \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
podman run -d --pod matomo -v matomo:/var/matomo quay.io/hygorhernane/matomo-fpm:6.0
podman run -d --pod matomo --mount type=image,source=quay.io/hygorhernane/matomo-fpm:6.0,destination=/app \
  -v matomo:/var/matomo:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

Then open http://localhost:8080 and use `127.0.0.1` as the database server.

## What doesn't work here, by design

- **Plugins from the Marketplace:** their code would land in the read-only tree. Build them into a site image
  (`FROM matomo-fpm`, copy the plugin into `plugins/`, activate it with `matomo-console plugin:activate`).
- **Matomo updating itself:** core updates come from new images.
- **A writable `matomo.js`:** plugins that extend the JavaScript tracker need it writable; Matomo's diagnostics
  report this as a warning.

The nginx site runs only Matomo's entry points (`index.php`, `matomo.php`, `piwik.php`, `js/index.php`) and refuses
`config/`, `tmp/`, `core/`, `vendor/`, the console and any other PHP file.
