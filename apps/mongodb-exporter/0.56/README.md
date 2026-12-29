# mongodb-exporter 0.56

MongoDB exporter 0.56.0, Prometheus metrics of MongoDB. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The program stops nothing when the server is away: its metric `mongodb_up` says so.

| Port / variable / argument | What |
|---|---|
| 9216 | `/metrics` |
| `MONGODB_URI` | `mongodb://user:password@host:27017/admin`, from a Secret; the user needs the role `clusterMonitor` |
| `--collect-all` | Argument: every metric, also for each collection |
