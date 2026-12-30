# snipeit-fpm 8.8

[Snipe-IT](https://snipeitapp.com) 8.8 (IT asset management, Laravel) on [php-fpm](../../php-fpm/8.5) (Red Hat's
hardened PHP-FPM 8.5; no shell, no package manager; the start-up script is PHP). Dependencies come from the
release's `composer.lock`. Serves FastCGI on port 9000; the generic [nginx](../../nginx/1.30) image sits in front with
[`nginx-site.conf`](nginx-site.conf) and reads the code straight from this image (image volume).

Configured only by environment variables, with the names from Snipe-IT's `.env.example` (there is no `.env` file).
The code is read-only. `storage/` (sessions, cache, private uploads, OAuth keys, backups) and `public/uploads` live
in `/var/snipeit` (a volume). Back it up, with the database. Logs go to the container log.

| Variable | Notes |
|---|---|
| `APP_KEY` | required: `base64:` followed by 32 random bytes in base64. Keep it: it encrypts stored data |
| `APP_URL` | the address people use, for example `https://assets.example.com` |
| `APP_TRUSTED_PROXIES` | the router's addresses (or a CIDR), so Laravel trusts its `X-Forwarded-*` headers |
| `DB_CONNECTION`, `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
| `MAIL_*`, `LDAP_*`, `REDIS_*`, `SESSION_DRIVER`, `CACHE_DRIVER` | as in Snipe-IT's documentation |

## Install

`snipeit-install` does what the web setup wizard does: runs the database migrations, makes the OAuth keys, creates
the first admin and saves the settings record. Running it again only migrates, so it also fits as an upgrade Job.

| Variable | Default |
|---|---|
| `SNIPEIT_ADMIN_PASSWORD` (or `_FILE`) | required, 10 characters or more |
| `SNIPEIT_ADMIN_USERNAME`, `SNIPEIT_ADMIN_EMAIL` | `admin`, `admin@example.com` |
| `SNIPEIT_ADMIN_FIRST_NAME`, `SNIPEIT_ADMIN_LAST_NAME` | `Admin`, `User` |
| `SNIPEIT_SITE_NAME`, `SNIPEIT_LOCALE`, `SNIPEIT_CURRENCY` | `Snipe-IT Asset Management`, `en-US`, `USD` |

`artisan` runs Laravel's console, for example `artisan snipeit:ldap-sync`. `artisan schedule:run` does not work here: it
starts every task through a shell, which the image does not have. Run the tasks you need on their own schedule, for
example `artisan snipeit:inventory-alerts`, `snipeit:expiring-alerts`, `snipeit:expected-checkin` and
`snipeit:upcoming-audits` once a day (the Helm chart does this for you).

## Try it with podman

```sh
podman pod create --name snipe -p 8080:8080
podman run -d --pod snipe --name db -e MYSQL_USER=snipe -e MYSQL_PASSWORD=snipe -e MYSQL_DATABASE=snipe \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
ENV="-e APP_KEY=base64:$(head -c32 /dev/urandom | base64) -e APP_URL=http://localhost:8080 -e DB_HOST=127.0.0.1 \
  -e DB_DATABASE=snipe -e DB_USERNAME=snipe -e DB_PASSWORD=snipe -e APP_TRUSTED_PROXIES=127.0.0.1"
podman run --rm --pod snipe $ENV -v snipe:/var/snipeit -e SNIPEIT_ADMIN_PASSWORD=change-me-please \
  quay.io/hygorhernane/snipeit-fpm:8.8 snipeit-install
podman run -d --pod snipe $ENV -v snipe:/var/snipeit quay.io/hygorhernane/snipeit-fpm:8.8
podman run -d --pod snipe --mount type=image,source=quay.io/hygorhernane/snipeit-fpm:8.8,destination=/app \
  -v snipe:/var/snipeit:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.30
```

The database backups that Snipe-IT runs itself call `mysqldump`, which isn't in the image: back up with the
database's own tools instead. The nginx site runs only `public/index.php` and refuses hidden files and PHP under
`uploads/`.
