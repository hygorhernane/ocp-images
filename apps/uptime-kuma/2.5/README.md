# uptime-kuma 2.5

Uptime Kuma 2.5.13, uptime monitoring with status pages, on Red Hat's hardened Node.js 24 image (Red Hat Hardened
Images). The source is the release tag, with its commit pinned; the server packages come from its `package-lock.json`
(`npm ci --omit=dev`), and the built web front end is the release's `dist.tar.gz`, digest pinned. No package manager;
runs as any UID with a read-only root. Red Hat's Node.js image keeps a shell.

Left out from upstream's image: the embedded MariaDB (use SQLite or an external MariaDB/MySQL), Chromium (the "real
browser" monitor) and Apprise (Uptime Kuma's own notification providers still work). ICMP ping monitors need raw
sockets, which `restricted-v2` doesn't allow; use HTTP, TCP or DNS monitors.

| Path / port | What |
|---|---|
| `/app/data` | Database (SQLite), uploads, screenshots (persistent volume) |
| `/tmp` | Writable |
| 3001 | HTTP and Socket.IO (WebSocket); put a Route in front |

Database, from Uptime Kuma's own variables:

| Variable | Value |
|---|---|
| `UPTIME_KUMA_DB_TYPE` | `sqlite`, or `mariadb` for an external MariaDB/MySQL; unset shows the setup page |
| `UPTIME_KUMA_DB_HOSTNAME`, `_PORT`, `_NAME`, `_USERNAME`, `_PASSWORD` | external database |

The admin user is created in the web UI on first visit. `/metrics` asks for a login (401 without one).

Tested locally and on OpenShift under `restricted-v2` with SQLite: admin set-up, login and an HTTP monitor over
Socket.IO through the Route, monitor kept after a pod restart.
