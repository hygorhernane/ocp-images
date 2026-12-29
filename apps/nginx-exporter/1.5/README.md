# nginx-exporter 1.5

NGINX Prometheus Exporter 1.5.5, Prometheus metrics of NGINX. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / argument | What |
|---|---|
| 9113 | `/metrics` |
| `--nginx.scrape-uri=http://127.0.0.1:8081/stub_status` | Address of NGINX's `stub_status` page |
