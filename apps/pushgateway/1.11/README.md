# pushgateway 1.11

Pushgateway 1.11.4, receives metrics from short jobs for Prometheus. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port | What |
|---|---|
| `/data` | Metrics kept across restarts |
| 9091 | Push and scrape (`/metrics`), web page, `/-/ready` |
