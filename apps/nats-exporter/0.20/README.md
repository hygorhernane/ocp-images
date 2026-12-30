# nats-exporter 0.20

prometheus-nats-exporter 0.20.3, turns the numbers of a NATS server into Prometheus metrics. Built from the project's source with a current Go, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Runs beside the server and reads its monitoring port, usually `http://127.0.0.1:8222`.

| Port / argument | What |
|---|---|
| 7777 | `/metrics` |
| `-varz`, `-connz`, `-routez`, `-jsz=all`, `-healthz` | Which numbers to read |
| last argument | Address of the server's monitoring port |
