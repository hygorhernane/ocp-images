# php-fpm 8.1

PHP-FPM 8.1.34 for PHP apps served behind nginx, built on our [php 8.1](../../php/8.1) image: no shell, no
package manager, runs as any UID. **End of life since 31 December 2025: no more security fixes from PHP.** Kept only for apps that cannot move yet, such as older Moodle 4.5 LTS sites with plugins that need 8.1.

It adds only the `php-fpm` package from the same package set as `php 8.1`, and the FPM settings Red Hat uses in its
own PHP-FPM image (no systemd, pid in `/tmp`, logs to stderr), plus ours. The `php` layers stay shared.

Settings: errors and access log to stderr, sessions in `/tmp` (use Redis with several replicas), health at
`/fpm-ping`, status at `/fpm-status`, port 9000.

```sh
hack/build-rpms.sh apps/php/8.1 && hack/build.sh apps/php/8.1 && hack/build.sh apps/php-fpm/8.1
```
