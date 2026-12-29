# headscale 0.29

Headscale 0.29.9, coordination server for Tailscale clients. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Clients join with `tailscale up --login-server https://vpn.example.com`. Administration is the same program inside the pod: `headscale users create ana`, `headscale preauthkeys create --user 1`.

| Path / port / variable | What |
|---|---|
| `/var/lib/headscale` | SQLite database and the server's key: needs a volume, and a backup |
| `/etc/headscale/config.yaml` | Configuration |
| 8080, 9090, 50443 | Clients and API (`/health`), `/metrics`, gRPC |
| `HEADSCALE_SERVER_URL` | Public address: set it |
