# wordpress-fpm 7.2

WordPress 7.2 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no shell, no package manager; the
start-up script is PHP), with [WP-CLI](https://wp-cli.org) 3.0. Serves FastCGI on port 9000; the generic
[nginx](../../nginx/1.26) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads the code straight
from this image (image volume).

WordPress core is read-only and is updated by new images, not by WordPress itself (core auto-updates are off).
Everything WordPress writes is in `/var/wordpress` (a volume): `wp-content` (themes, plugins, uploads), seeded with
the bundled themes and plugins on first start, and `keys.php`, the keys and salts generated once. Back it up.

| Variable | Default |
|---|---|
| `WORDPRESS_DB_HOST`, `WORDPRESS_DB_NAME`, `WORDPRESS_DB_USER`, `WORDPRESS_DB_PASSWORD` | `mysql`, `wordpress`, `wordpress`, empty (MySQL or MariaDB) |
| `WORDPRESS_URL` | unset: WordPress uses the address in its database |
| `WORDPRESS_TABLE_PREFIX` | `wp_` |
| `WORDPRESS_AUTH_KEY` … `WORDPRESS_NONCE_SALT` | unset: generated once into `/var/wordpress/keys.php` |
| `WORDPRESS_DISABLE_WP_CRON` | `false`; set `true` when a CronJob runs `wp cron event run --due-now` |
| `WORDPRESS_DEBUG` | `false`; errors go to the container log |
| `WORDPRESS_CONFIG_EXTRA` | PHP code added to `wp-config.php` |

Every variable can also be read from a file: set `NAME_FILE` (for example `WORDPRESS_DB_PASSWORD_FILE`).

## Try it with podman

```sh
podman pod create --name wp -p 8080:8080
podman run -d --pod wp --name db -e MYSQL_USER=wp -e MYSQL_PASSWORD=wp -e MYSQL_DATABASE=wp \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
ENV="-e WORDPRESS_DB_HOST=127.0.0.1 -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=wp"
podman run -d --pod wp $ENV -v wp:/var/wordpress quay.io/hygorhernane/wordpress-fpm:7.2
podman run --rm --pod wp $ENV -v wp:/var/wordpress quay.io/hygorhernane/wordpress-fpm:7.2 \
  wp core install --url=http://localhost:8080 --title=Demo --admin_user=admin --admin_password=change-me \
  --admin_email=admin@example.com --skip-email
podman run -d --pod wp --mount type=image,source=quay.io/hygorhernane/wordpress-fpm:7.2,destination=/app \
  -v wp:/var/wordpress:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

`wp` works in any container from this image: `wp plugin install <name> --activate`, `wp theme list`,
`wp cron event run --due-now`.

The nginx site refuses `wp-config.php`, `xmlrpc.php`, hidden files and any PHP file under uploads.
