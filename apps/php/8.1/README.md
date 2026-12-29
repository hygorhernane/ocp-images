# php 8.1

PHP 8.1.34 command line with the extensions common PHP apps need, built the way Red Hat builds its Hardened
Images: an empty root filled only with packages, in Red Hat's Hummingbird builder, from the public Hummingbird
repository. No shell, no package manager, runs as any UID (default 65532). **End of life since 31 December 2025: no more security fixes from PHP.** Kept only for apps that cannot move yet, such as older Moodle 4.5 LTS sites with plugins that need 8.1.

Red Hat publishes PHP 8.5 only, so this series' PHP packages are built first, in the same builder, from Fedora's
recipe for PHP 8.1 ([rpm/](rpm), origin in [rpm/ORIGIN](rpm/ORIGIN); Red Hat's own Hummingbird PHP package is Fedora's
recipe too). Everything else in the image is Red Hat's own Hummingbird packages, checked against Red Hat's key.

Included: intl, gd (PHP's bundled gd: JPEG, PNG, WebP, FreeType), zip, pgsql, mysqlnd, ldap, soap, bcmath, gmp,
sodium, mbstring, opcache, pcntl, posix, curl, openssl, and redis, apcu and zip from PECL source (checksums pinned).
Left out because their build libraries are not public: ODBC, SNMP, Enchant, pspell, tidy, FreeTDS, Firebird and the
Berkeley DB, qdbm and Tokyo Cabinet DBA back ends ([hack/patch-php-spec.py](../../../hack/patch-php-spec.py)).

Build it yourself:

```sh
hack/build-rpms.sh apps/php/8.1      # PHP packages, in Red Hat's Hummingbird builder (about 20 minutes)
hack/build.sh apps/php/8.1           # the image, from those packages
```

For web apps behind nginx, use [php-fpm 8.1](../../php-fpm/8.1), which is built on this image.
