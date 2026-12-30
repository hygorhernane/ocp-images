# joomla-fpm 6.2

Joomla 6.2 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no shell, no package manager; the
start-up script is PHP). Serves FastCGI on port 9000; the generic [nginx](../../nginx/1.30) image sits in front with
[`nginx-site.conf`](nginx-site.conf) and reads the code straight from this image (image volume).

The code is read-only. Everything Joomla writes is in `/var/joomla` (a volume): `configuration.php`, `images/` and
`files/` (media), the language overrides, `tmp/`, `logs/` and the caches. Joomla's own `defines.php` hook points the
configuration there, and the other folders are links into the volume. Back it up.

Extensions and templates can't be installed from the admin pages, because their code would land in the read-only
tree: build them into a site image (`FROM joomla-fpm`, copy the extension in, then register it with
`joomla extension:discover:install`). Joomla core updates come from new images.

## Install

`joomla-install` runs Joomla's own command-line installer into an empty database (MySQL or MariaDB with `mysqli`,
or PostgreSQL with `pgsql`). The installer is kept outside the web root (`/usr/share/joomla/installation`), so the
site never offers it; its last step, deleting its own folder, is expected to fail there and is reported as such.

| Variable | Default |
|---|---|
| `JOOMLA_DB_TYPE` | `mysqli` (or `pgsql`) |
| `JOOMLA_DB_HOST`, `JOOMLA_DB_NAME`, `JOOMLA_DB_USER`, `JOOMLA_DB_PASSWORD` | `mysql`, `joomla`, `joomla`, required |
| `JOOMLA_DB_PREFIX` | `jos_` |
| `JOOMLA_SITE_NAME` | `Joomla` |
| `JOOMLA_ADMIN_USERNAME`, `JOOMLA_ADMIN_USER` (real name), `JOOMLA_ADMIN_EMAIL` | `admin`, `Administrator`, `admin@example.com` |
| `JOOMLA_ADMIN_PASSWORD` | required, at least 12 characters |
| `JOOMLA_DATA_DIR` | `/var/joomla` |

Every variable can also be read from a file: set `NAME_FILE`. After the install, settings are changed in Joomla's
Global Configuration, which writes `configuration.php` in the volume.

`joomla` runs Joomla's command line: `joomla user:list`, `joomla core:check-updates`, `joomla config:get <name>`.

## Try it with podman

```sh
podman pod create --name joomla -p 8080:8080
podman run -d --pod joomla --name db -e MYSQL_USER=joomla -e MYSQL_PASSWORD=joomla -e MYSQL_DATABASE=joomla \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
podman run --rm --pod joomla -v joomla:/var/joomla -e JOOMLA_DB_HOST=127.0.0.1 -e JOOMLA_DB_PASSWORD=joomla \
  -e JOOMLA_ADMIN_PASSWORD=change-me-please quay.io/hygorhernane/joomla-fpm:6.2 joomla-install
podman run -d --pod joomla -v joomla:/var/joomla quay.io/hygorhernane/joomla-fpm:6.2
podman run -d --pod joomla --mount type=image,source=quay.io/hygorhernane/joomla-fpm:6.2,destination=/app \
  -v joomla:/var/joomla:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.30
```

The nginx site refuses `configuration.php`, `defines.php`, the libraries, the command line, logs, caches, hidden
files and any PHP file under `images/` or `files/`.
