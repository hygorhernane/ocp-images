# php 8.5

The base of the PHP family: Red Hat's hardened PHP 8.5 command line (Red Hat Hardened Images,
`registry.access.redhat.com/hi/php:8.5.x`) with the extensions common PHP apps need. No shell, no package manager,
runs as any UID (default 65532).

Added on top of Red Hat's image:
- intl, gd, zip, pgsql, ldap, soap, bcmath, gmp: Red Hat's hardened packages, installed with the matching
  `-builder` image;
- redis 6.4.0 and apcu 5.2.0: built from PECL source against the same PHP, checksums pinned;
- the shell and shell tools are removed (Red Hat's command-line image keeps them; its PHP-FPM image does not).

Sodium, mbstring, opcache, pcntl, posix, curl and openssl come from Red Hat's image. The package database is kept, so
scanners list what is really inside. The build fails if a listed module is missing or a shell or package manager is
found.

Settings (`/etc/php.d/90-container.ini`): errors to stderr, no version header, UTC, sessions in `/tmp`.

```Dockerfile
FROM quay.io/hygorhernane/php:8.5.14
COPY --chown=0:0 tool/ /var/www/html/
CMD ["/var/www/html/run.php"]
```

For web apps behind nginx, use [php-fpm](../../php-fpm/8.5), which is built on this image.
