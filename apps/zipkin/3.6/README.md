# zipkin 3.6

Zipkin 3.6.1, distributed tracing server, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Keeps traces in memory unless a storage is set.

| Port / variable | What |
|---|---|
| 9411 | Collector (`/api/v2/spans`), API, web page, `/health`, `/prometheus` |
| `STORAGE_TYPE`, `ES_HOSTS` | `elasticsearch` and the address of OpenSearch or Elasticsearch; or `cassandra3`, `mysql` |
