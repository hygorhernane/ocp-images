# blackbox-exporter 0.30

Blackbox exporter 0.30.0, checks websites, certificates and ports from the outside. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port / variable | What |
|---|---|
| `/etc/blackbox-exporter/blackbox.yml` | The kinds of checks: `http_2xx`, `tcp_connect` and others. Mount your own for more |
| 9115 | `/probe?target=https://example.com&module=http_2xx`, `/metrics` |

`probe_ssl_earliest_cert_expiry` tells when a certificate ends. Ping (`icmp`) needs a permission that OpenShift does not give by default.
