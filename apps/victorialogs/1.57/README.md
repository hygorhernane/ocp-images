# victorialogs 1.57

VictoriaLogs 1.57.0, log database with LogsQL (single node). It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Takes logs from Vector, Fluent Bit, OpenTelemetry, Loki clients and the Elasticsearch bulk API.

| Path / port | What |
|---|---|
| `/vlogs` | Data: needs a volume |
| 9428 | Ingestion (`/insert/...`), queries (`/select/logsql/query`), web page (`/select/vmui`), `/health`, `/metrics` |
