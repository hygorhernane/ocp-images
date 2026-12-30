# moodle-fpm 4.5 (LTS)

Moodle 4.5 LTS on [php-fpm 8.3](../../php-fpm/8.3) (hardened PHP-FPM on Red Hat's Hummingbird packages: no shell, no
package manager). Moodle 4.5 supports PHP 8.1 to 8.3; 8.3 has security fixes until the end of 2027. Serves FastCGI
on port 9000; a web server (the generic [nginx](../../nginx/1.30) image with `nginx-site.conf` from this folder, or
your own) sits in front. Code is read-only; data goes to `/var/moodledata`.

Differences from [moodle-fpm 5.3](../5.3): Moodle 4.5 ships its third-party libraries in `lib/` (no Composer step),
has no `public/` folder (the whole code folder is the web root, so `nginx-site.conf` denies `config.php`, `lib/db/`,
`admin/cli/` and the other internal paths), and has no router (`routerconfigured` is not set).

## Configuration

Environment variables, read by `config.php`. Any variable `NAME_FILE` is read from that file instead (Secrets).

| Variable | Default |
|---|---|
| `MOODLE_URL` | `http://localhost:8080` |
| `MOODLE_DATABASE_TYPE` | `pgsql` (also `mariadb`, `mysqli`) |
| `MOODLE_DATABASE_HOST`, `_PORT`, `_NAME`, `_USER`, `_PASSWORD`, `_PREFIX` | `postgresql`, default port, `moodle`, `moodle`, empty, `mdl_` |
| `MOODLE_DATA_DIR` | `/var/moodledata` |
| `MOODLE_SSL_PROXY` | `true` when `MOODLE_URL` is https |
| `MOODLE_REVERSE_PROXY` | `false` |
| `MOODLE_REDIS_HOST`, `_PORT`, `_PASSWORD`, `_PREFIX` | Redis sessions when the host is set |

## Plugins

Plugins are listed with a download URL and a SHA-256 checksum, and installed by `moodle-plugins`:

```json
[
  {"component": "block_xp", "url": "https://marketplace.moodle.com/api/plugins/block_xp/versions/2026100300/download",
   "sha256": "8a7dce9ad70bd3bbf4d6d490cc231f4cef2db21f458b57e38fd9552fa4cebc2f"}
]
```

- The folder comes from Moodle's plugin-type map, sub-plugins included. Set `"path"` only for unusual cases.
- The tool checks the checksum, accepts only https, and checks that the archive's `version.php` declares the
  component you named.
- Get an entry for any plugin in the Moodle directory (which publishes only MD5):
  `podman run --rm --entrypoint moodle-plugins quay.io/hygorhernane/moodle-fpm:4.5 lookup block_xp --moodle 4.5`

**Site image (production):** your plugins built into your own image.

```Dockerfile
FROM quay.io/hygorhernane/moodle-fpm:4.5
COPY plugins.json /etc/moodle-plugins.json
USER 0
# No shell in the image: use the JSON form of RUN.
RUN ["/usr/local/bin/moodle-plugins", "install", "--list", "/etc/moodle-plugins.json"]
USER 65532
```

**At start-up (labs):** `moodle-plugins install --dest /plugins` writes into a volume instead of the code
folder; the Helm chart's `plugins:` value uses this.

After a plugin is added or updated, run Moodle's upgrade (`php admin/cli/upgrade.php --non-interactive`);
the Helm chart does this in its upgrade Job.
