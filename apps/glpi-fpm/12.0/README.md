# glpi-fpm 12.0

GLPI 12 (IT service management and inventory) on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5,
with sodium; no shell, no package manager; the start-up script is PHP). Serves FastCGI on port 9000; nginx sits in front. Code is read-only; everything GLPI writes is in
`/var/glpi` (config with the encryption key, files, logs, marketplace plugins).

| Variable | Default |
|---|---|
| `GLPI_CONFIG_DIR` | `/var/glpi/config` (holds `config_db.php` and `glpicrypt.key`: back it up, keep it secret) |
| `GLPI_VAR_DIR` | `/var/glpi/files` |
| `GLPI_LOG_DIR` | `/var/glpi/logs` |
| `GLPI_MARKETPLACE_DIR` | `/var/glpi/marketplace` |

## Try it with podman

```sh
podman pod create --name glpi -p 8080:8080
podman run -d --pod glpi --name db -e MYSQL_USER=glpi -e MYSQL_PASSWORD=glpi -e MYSQL_DATABASE=glpi \
  -e MYSQL_ROOT_PASSWORD=root quay.io/sclorg/mariadb-1011-c10s
podman run --rm --pod glpi -v glpi:/var/glpi quay.io/hygorhernane/glpi-fpm:12.0 \
  php bin/console db:install --db-host=127.0.0.1 --db-name=glpi --db-user=glpi --db-password=glpi --no-interaction
podman run -d --pod glpi -v glpi:/var/glpi quay.io/hygorhernane/glpi-fpm:12.0
podman run -d --pod glpi --mount type=image,source=quay.io/hygorhernane/glpi-fpm:12.0,destination=/app \
  -v ./nginx-site.conf:/etc/nginx/conf.d/default.conf:ro quay.io/hygorhernane/nginx:1.26
```

GLPI allows session cookies only over HTTPS. Put a TLS proxy in front (an OpenShift Route does this), or for a
local test send `X-Forwarded-Proto: https`. Change the default accounts (`glpi`, `tech`, `normal`, `post-only`)
right after install.
