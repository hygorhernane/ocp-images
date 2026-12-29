# elasticsearch-exporter 1.11

Elasticsearch exporter 1.11.0, Prometheus metrics of Elasticsearch and OpenSearch. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / variable / argument | What |
|---|---|
| 9114 | `/metrics`, `/healthz` |
| `--es.uri=https://search:9200` | Address of the server, as an argument; without it only the exporter's own metrics appear |
| `ES_USERNAME`, `ES_PASSWORD`, `ES_API_KEY` | Sign-in, from a Secret |
| `--es.ca`, `--es.all`, `--es.indices` | Certificate of the server, all nodes, metrics for each index |
