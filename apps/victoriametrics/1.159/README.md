# victoriametrics 1.159

VictoriaMetrics 1.159.0, time series database, Prometheus-compatible (single node). It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Arguments after the image name replace the defaults (`-storageDataPath=/storage -httpListenAddr=:8428`); add `-retentionPeriod=90d` and others there.

| Path / port | What |
|---|---|
| `/storage` | Data: needs a volume |
| 8428 | Remote write (`/api/v1/write`), PromQL (`/api/v1/query`), web page (`/vmui`), `/health`, `/metrics` |
