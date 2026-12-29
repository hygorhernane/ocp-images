# nats 2.15

NATS server 2.15 (release binary, SHA-256 checked) on UBI 10 minimal, JetStream on with storage in `/data`.
Ports: 4222 clients, 6222 cluster, 8222 monitoring (`/healthz`). Any UID, read-only root. Arguments after the image
name replace the defaults (`--jetstream --store_dir /data --http_port 8222`).
