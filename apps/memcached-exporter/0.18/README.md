# memcached-exporter 0.18

Memcached exporter 0.18.0, Prometheus metrics of Memcached. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The program stops nothing when the server is away: its metric `memcached_up` says so.

| Port / argument | What |
|---|---|
| 9150 | `/metrics` |
| `--memcached.address=memcached:11211` | The server |
