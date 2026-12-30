# drupal-fpm 11.5

Drupal 11.5 on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no shell, no package manager; the
start-up script is PHP), with [Drush](https://www.drush.org) 13. Built the way Drupal recommends: Composer from
`drupal/recommended-project`, where `drupal/core-recommended` pins every dependency. Serves FastCGI on port 9000;
the generic [nginx](../../nginx/1.30) image sits in front with [`nginx-site.conf`](nginx-site.conf) and reads the
code straight from this image (image volume).

The code is read-only. Everything Drupal writes is in `/var/drupal` (a volume): public files (`files/`, linked from
`web/sites/default/files`), private files (`private/`), the configuration sync folder (`config/sync`) and
`hash_salt.txt`, generated once. Back it up.

| Variable | Default |
|---|---|
| `DRUPAL_DB_DRIVER` | `pgsql` (or `mysql`) |
| `DRUPAL_DB_HOST`, `DRUPAL_DB_PORT`, `DRUPAL_DB_NAME`, `DRUPAL_DB_USER`, `DRUPAL_DB_PASSWORD` | `postgresql`, by driver, `drupal`, `drupal`, empty |
| `DRUPAL_HASH_SALT` | unset: generated once into `/var/drupal/hash_salt.txt` |
| `DRUPAL_TRUSTED_HOSTS` | unset; comma-separated host names, for example `www.example.com` |
| `DRUPAL_REVERSE_PROXY_ADDRESSES` | the address the request comes from (the router) |

Every variable can also be read from a file: set `NAME_FILE`. Extra settings go in `/var/drupal/settings.local.php`.

## Install

`drush site:install` runs shell commands to empty the database first, and this image has no shell. Use
`drupal-install`, which calls the same Drupal installer directly, into an empty database:

| Variable | Default |
|---|---|
| `DRUPAL_ADMIN_PASSWORD` (or `_FILE`) | required |
| `DRUPAL_RECIPE` | unset; a recipe folder such as `core/recipes/standard` |
| `DRUPAL_PROFILE` | `standard`, when no recipe is given |
| `DRUPAL_SITE_NAME`, `DRUPAL_SITE_MAIL`, `DRUPAL_ADMIN_USER`, `DRUPAL_ADMIN_MAIL`, `DRUPAL_LANGCODE` | `Drupal`, `admin@example.com`, `admin`, the site mail, `en` |

With another language than `en`, `drupal-install` also downloads the translations from `localize.drupal.org` (with a recipe).

The rest of Drush works: `drush status`, `drush cron`, `drush cache:rebuild`, `drush updatedb`, `drush pm:install`,
`drush config:import`, `drush recipe <folder>`. Drush normally starts its second process through a shell; the build
changes that one place ([`drush-without-shell.php`](drush-without-shell.php)) and stops if Drush's code there is not the expected one. The `drush sql:*` commands need the database client tools and a
shell, so they don't work here; back up with the database's own tools.

## Try it with podman

```sh
podman pod create --name drupal -p 8080:8080
podman run -d --pod drupal --name db -e POSTGRESQL_USER=drupal -e POSTGRESQL_PASSWORD=drupal \
  -e POSTGRESQL_DATABASE=drupal quay.io/fedora/postgresql-18
ENV="-e DRUPAL_DB_HOST=127.0.0.1 -e DRUPAL_DB_PASSWORD=drupal"
podman run --rm --pod drupal $ENV -v drupal:/var/drupal -e DRUPAL_ADMIN_PASSWORD=change-me \
  -e DRUPAL_RECIPE=core/recipes/standard quay.io/hygorhernane/drupal-fpm:11.5 drupal-install
podman run -d --pod drupal $ENV -v drupal:/var/drupal quay.io/hygorhernane/drupal-fpm:11.5
podman run -d --pod drupal --mount type=image,source=quay.io/hygorhernane/drupal-fpm:11.5,destination=/app \
  -v drupal:/var/drupal:ro -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.30
```

The nginx site runs only Drupal's front controllers (`index.php`, `update.php`, `core/install.php`,
`core/rebuild.php`, `core/authorize.php`); every other `.php` path, `settings.php` included, gets 404.

Drupal 12 is out, but no stable Drush supports it yet (Drush 15 is a release candidate). The 12 series follows when
Drush 15 is stable.
