# phpmyadmin-fpm 5.2

[phpMyAdmin](https://www.phpmyadmin.net) 5.2 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no
shell, no package manager; the start-up script is PHP). Serves FastCGI on port 9000; the generic
[nginx](../../nginx/1.26) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads the code straight
from this image (image volume). The download is checked against the release signature
([`keys/phpmyadmin-release.asc`](keys/phpmyadmin-release.asc)), then pinned by checksum.

Stateless: no volume. Settings come from environment variables (names follow the upstream container image), and
temporary files go to `/tmp`. The setup wizard and the version check are removed.

| Variable | Default |
|---|---|
| `PMA_HOST` or `PMA_HOSTS` (comma-separated) | `db` |
| `PMA_PORT` or `PMA_PORTS` | `3306` |
| `PMA_VERBOSE` or `PMA_VERBOSES` | server labels on the login page |
| `PMA_ARBITRARY` | `0`; `1` lets users type any server name |
| `PMA_BLOWFISH_SECRET` | unset: one is made per container. Set it (64 hex characters) when running more than one replica |
| `PMA_CONTROLUSER`, `PMA_CONTROLPASS`, `PMA_PMADB` | unset; enable phpMyAdmin's configuration storage |
| `PMA_ABSOLUTE_URI` | unset; the public address, when a proxy changes the path |
| `PMA_LOGIN_COOKIE_VALIDITY` | `1440` seconds |

Every variable can also be read from a file: set `NAME_FILE`. Extra settings go in
`/etc/phpmyadmin/config.user.inc.php` (mount it from a ConfigMap).

## Try it with podman

```sh
podman pod create --name pma -p 8080:8080
podman run -d --pod pma --name db -e MYSQL_USER=app -e MYSQL_PASSWORD=app -e MYSQL_DATABASE=app \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
podman run -d --pod pma -e PMA_HOST=127.0.0.1 quay.io/hygorhernane/phpmyadmin-fpm:5.2
podman run -d --pod pma --mount type=image,source=quay.io/hygorhernane/phpmyadmin-fpm:5.2,destination=/app \
  -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

phpMyAdmin is a database console: publish it only behind an authenticating proxy or on a private Route. The nginx
site runs only `index.php`, `js/messages.php` and `url.php`, and refuses the libraries, templates, `vendor/` and
`config.inc.php`.
