# statsd-exporter 0.31

statsd_exporter 0.31.0, turns StatsD metrics into Prometheus metrics. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Used by Airflow and other apps that only speak StatsD.

| Port / argument | What |
|---|---|
| 9125 (TCP and UDP) | StatsD input |
| 9102 | `/metrics` |
| `--statsd.mapping-config=/etc/statsd/mapping.yaml` | Names and labels |
