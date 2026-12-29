# clamav-icap 0.6

c-icap 0.6 with its ClamAV module, on UBI 10: an ICAP server (port 1344, service `avscan`) that apps such as
Nextcloud use to scan uploads. It passes files to clamd by path, so it must share the scan folder `/scan` with
clamd (same pod, an `emptyDir`).

**Fails closed.** c-icap on its own answers "allowed" for every file when clamd was not reachable at its start or
stops answering later. This image starts c-icap only after clamd answers, and stops it (the container restarts)
when clamd stops answering, so uploads get an error instead of passing unscanned.

| Variable | Default |
|---|---|
| `CLAMD_HOST`, `CLAMD_PORT` | `127.0.0.1`, `3310` |
| `C_ICAP_SCAN_DIR` | `/scan` |
| `CLAMD_CHECK_INTERVAL` | `5` (seconds) |
