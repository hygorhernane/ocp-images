# php-fpm 8.5

PHP-FPM 8.5 for PHP apps served behind nginx, built on our [php](../../php/8.5) image: Red Hat's hardened PHP
with the common extensions, no shell, no package manager, runs as any UID. This image only adds Red Hat's hardened
`php-fpm` package and the FPM settings Red Hat uses in its own PHP-FPM image (no systemd, pid in `/tmp`, logs to
stderr), plus ours. The `php` layers stay shared, so an app and a command-line tool on the same node pull them once.

Settings: errors and access log to stderr, sessions in `/tmp` (use Redis with several replicas), health at
`/fpm-ping`, status at `/fpm-status`, port 9000.

```Dockerfile
FROM quay.io/hygorhernane/php-fpm:8.5.14
COPY --chown=0:0 app/ /var/www/html/
# No shell: use the JSON form for any RUN step, or prepare files in an earlier build stage.
```

Used by [moodle-fpm](../../moodle-fpm/5.3), [glpi-fpm](../../glpi-fpm/12.0),
[limesurvey-fpm](../../limesurvey-fpm/7.16) and [nextcloud-fpm](../../nextcloud-fpm/34).
