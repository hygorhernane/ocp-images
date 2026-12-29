# keycloak 26.8

Keycloak 26.8 on Red Hat's OpenJDK 21 runtime (UBI 10): the official release (SHA-256 checked), pre-built for
PostgreSQL with health and metrics, so it starts with `start --optimized` and never rebuilds itself. Ports 8080
(HTTP), 9000 (health, metrics), 7800 (cluster). Keycloak's data folder is `/tmp/keycloak-data`; put realm files to
import in `/tmp/keycloak-data/import`. Any UID, read-only root.

Configure with Keycloak's own variables, for example:

```sh
KC_DB_URL=jdbc:postgresql://db/keycloak KC_DB_USERNAME=keycloak KC_DB_PASSWORD=...
KC_HOSTNAME=https://sso.example.org KC_HTTP_ENABLED=true KC_PROXY_HEADERS=xforwarded
KC_BOOTSTRAP_ADMIN_USERNAME=admin KC_BOOTSTRAP_ADMIN_PASSWORD=...
```

Probes: `/health/started`, `/health/ready`, `/health/live` on 9000. Several replicas form one cluster through the
database (JDBC_PING) without extra setup.
