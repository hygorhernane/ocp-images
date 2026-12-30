# nats-cli 0.5

nats 0.5.2, the command line client of NATS: streams, consumers, key-value buckets, objects, backups and speed tests. Built from the project's source with a current Go, on Red Hat's hardened minimal image with a small shell. Runs as any UID with a read-only root (needs a writable `/tmp`).

```sh
podman run --rm -it -e NATS_URL=nats://nats.example.com:4222 -e NATS_USER=app -e NATS_PASSWORD=... ocp/nats-cli stream ls
```

| Variable | What |
|---|---|
| `NATS_URL` | Address of the server |
| `NATS_USER`, `NATS_PASSWORD` | Sign-in |
| `NATS_CA`, `NATS_CERT`, `NATS_KEY` | Certificate authority, own certificate and key |
