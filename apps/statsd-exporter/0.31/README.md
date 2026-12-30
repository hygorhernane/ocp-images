# statsd-exporter 0.31

statsd_exporter 0.31.0, turns StatsD metrics into Prometheus metrics. Built from the project's source with a current Go and updated network libraries, because its own release program carries known holes, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Used by Airflow and other apps that only speak StatsD.

| Port / argument | What |
|---|---|
| 9125 (TCP and UDP) | StatsD input |
| 9102 | `/metrics` |
| `--statsd.mapping-config=/etc/statsd/mapping.yaml` | Names and labels |
