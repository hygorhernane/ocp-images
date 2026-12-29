# valkey 9.2

Valkey (the open-source Redis fork) 9.2, built from the release source (checksum from valkey-hashes) with TLS, on
UBI 10. Default config is a cache: no RDB snapshots, no AOF. Port 6379. Any UID, read-only root.

| Variable | Use |
|---|---|
| `VALKEY_PASSWORD` / `VALKEY_PASSWORD_FILE` | Adds `--requirepass` (recommended) |

Extra arguments after the image name go to `valkey-server`, for example `--appendonly yes` with a volume on `/data`.

```sh
podman run -d -p 6379:6379 -e VALKEY_PASSWORD=secret quay.io/hygorhernane/valkey:9.2
```
