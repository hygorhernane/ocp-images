# php-fpm 8.2

PHP-FPM 8.2.37 for PHP apps served behind nginx, built on our [php 8.2](../../php/8.2) image: no shell, no
package manager, runs as any UID. Security fixes end on 31 December 2026: use it only for apps that cannot move to 8.3 yet.

It adds only the `php-fpm` package from the same package set as `php 8.2`, and the FPM settings Red Hat uses in its
own PHP-FPM image (no systemd, pid in `/tmp`, logs to stderr), plus ours. The `php` layers stay shared.

Settings: errors and access log to stderr, sessions in `/tmp` (use Redis with several replicas), health at
`/fpm-ping`, status at `/fpm-status`, port 9000.

```sh
hack/build-rpms.sh apps/php/8.2 && hack/build.sh apps/php/8.2 && hack/build.sh apps/php-fpm/8.2
```
