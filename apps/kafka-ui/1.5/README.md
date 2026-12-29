# kafka-ui 1.5

Kafbat UI 1.5.1, web page for Apache Kafka clusters, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Works with Strimzi and Streams for Apache Kafka.

| Port / variable | What |
|---|---|
| 8080 | Web page (`/actuator/health`) |
| `KAFKA_CLUSTERS_0_NAME`, `KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS` | The first cluster; `_1_` for the second |
| `KAFKA_CLUSTERS_0_READONLY` | `true` to only look |
| `AUTH_TYPE` | `LOGIN_FORM`, `OAUTH2` or `LDAP`; without it anyone who reaches the page can use it |
