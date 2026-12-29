# apicurio-registry 3.4

Apicurio Registry 3.4.1, keeps OpenAPI, AsyncAPI, Avro and other schemas with their versions, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Keeps the schemas in memory unless a database is set.

| Port / variable | What |
|---|---|
| 8080 | API (`/apis/registry/v3`), also the Confluent-compatible one (`/apis/ccompat/v7`) |
| 9000 | `/health`, `/metrics` |
| `APICURIO_STORAGE_KIND=sql`, `APICURIO_STORAGE_SQL_KIND=postgresql`, `APICURIO_DATASOURCE_URL`, `APICURIO_DATASOURCE_USERNAME`, `APICURIO_DATASOURCE_PASSWORD` | PostgreSQL (`jdbc:postgresql://host/db`) |
| `APICURIO_REST_DELETION_ARTIFACT_ENABLED` | `true` to allow deletes |
| `QUARKUS_OIDC_TENANT_ENABLED=true`, `QUARKUS_OIDC_AUTH_SERVER_URL` | Sign-in with Keycloak; without it anyone who reaches the port can write |

The web page of version 3 is a separate program and not in this image.
