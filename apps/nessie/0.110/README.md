# nessie 0.110

Nessie 0.110.2, Iceberg catalog with Git-like branches, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Keeps the catalog in memory unless a store is set.

| Port / variable | What |
|---|---|
| 19120 | Nessie API (`/api/v2/config`), Iceberg REST catalog (`/iceberg`), web page |
| 9000 | `/q/health`, `/q/metrics` |
| `NESSIE_VERSION_STORE_TYPE` | `JDBC2` for PostgreSQL, with `QUARKUS_DATASOURCE_POSTGRESQL_JDBC_URL`, `QUARKUS_DATASOURCE_POSTGRESQL_USERNAME`, `QUARKUS_DATASOURCE_POSTGRESQL_PASSWORD` and `NESSIE_VERSION_STORE_PERSIST_JDBC_DATASOURCE=postgresql` |
| `NESSIE_SERVER_AUTHENTICATION_ENABLED`, `QUARKUS_OIDC_AUTH_SERVER_URL` | Login with OIDC (Keycloak) |
