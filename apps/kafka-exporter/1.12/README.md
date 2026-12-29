# kafka-exporter 1.12

Kafka exporter 1.12.0, Prometheus metrics of Kafka topics and consumer groups. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / argument | What |
|---|---|
| 9308 | `/metrics`, `/healthz` |
| `--kafka.server=kafka:9092` | A broker; repeat for more. The program stops when it finds none at the start |
| `--sasl.enabled`, `--sasl.username`, `--sasl.password`, `--tls.enabled` | Sign-in and TLS |
