# apache-exporter 1.1

Apache exporter 1.1.3, Prometheus metrics of the Apache web server. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The program stops nothing when the server is away: its metric `apache_up` says so.

| Port / argument | What |
|---|---|
| 9117 | `/metrics` |
| `--scrape_uri=http://127.0.0.1:8080/server-status?auto` | Apache's status page (`mod_status`) |
