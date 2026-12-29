# quickwit 0.9

Quickwit 0.9.3, search in logs and traces that are kept in S3. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

It has no accounts: put a sign-in in front of the page and a NetworkPolicy around it.

| Path / port / variable | What |
|---|---|
| `/quickwit/qwdata` | Data and indexes: needs a volume, unless both are in S3 |
| 7280, 7281 | Web page and API (`/health/livez`, `/health/readyz`, `/metrics`), gRPC with OpenTelemetry logs and traces |
| `QW_DEFAULT_INDEX_ROOT_URI`, `QW_METASTORE_URI` | `s3://bucket/indexes`, and `postgres://...` for the list of indexes |
| `QW_S3_ENDPOINT`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | S3 of OpenShift Data Foundation or Ceph |
