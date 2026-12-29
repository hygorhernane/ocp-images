# polaris 1.10

Apache Polaris 1.10.0, Iceberg REST catalog for Spark, Flink, Trino, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Keeps the catalog in memory unless a database is set. The administration tool is in the same image: `java -jar /opt/polaris/admin/quarkus-run.jar bootstrap -r POLARIS -c POLARIS,root,$SECRET`.

| Port / variable | What |
|---|---|
| 8181 | Management and catalog API |
| 8182 | `/q/health`, `/q/metrics` |
| `POLARIS_BOOTSTRAP_CREDENTIALS` | `POLARIS,root,<secret>`: first administrator (in-memory mode); without it a random secret goes to the log |
| `POLARIS_PERSISTENCE_TYPE=relational-jdbc`, `QUARKUS_DATASOURCE_JDBC_URL`, `QUARKUS_DATASOURCE_USERNAME`, `QUARKUS_DATASOURCE_PASSWORD` | PostgreSQL. Create the schema first (`create schema polaris_schema`), then run the bootstrap command once |
| `QUARKUS_DATASOURCE_JDBC_ADDITIONAL_JDBC_PROPERTIES_CURRENTSCHEMA` | Another schema name |
