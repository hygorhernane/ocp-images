# php-sodium 8.4

PHP-FPM 8.4 on UBI 10 packages, plus the extensions UBI does not ship (sodium, zip, Redis, APCu) from EPEL and
Remi's repository. Built into an empty root: no package manager, no compilers, no web server. Base image for the
PHP apps in this catalog (Moodle, GLPI, LimeSurvey, Nextcloud) and for any PHP app.

- PHP-FPM listens on port 9000 (FastCGI); put [nginx](../../nginx/1.26) in front.
- Modules: sodium, mbstring, xml, soap, intl, gd, bcmath, process, pdo, pgsql, mysqlnd, ldap, zip, apcu, redis6,
  opcache.
- Sessions go to `/tmp` (one replica); with several replicas use Redis/Valkey or the app's own session store.
- PHP-FPM is the default command, not a fixed entrypoint, so `php ...` and app command-line tools run directly.
- Any UID, group 0, read-only root.

```sh
podman run --rm quay.io/hygorhernane/php-sodium:8.4 php -m
```
