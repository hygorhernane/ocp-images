# rustdesk-server 1.1

RustDesk Server 1.1.16, own server for remote support with RustDesk. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Two programs, so two containers with the same volume: `hbbs` (default) introduces the computers to each other, `hbbr` carries the screen when they cannot reach each other directly. For `hbbr` set the command `/usr/local/bin/hbbr`.

| Path / port / variable | What |
|---|---|
| `/data` | The server's key and its list of computers: needs a volume. `id_ed25519.pub` is the key the RustDesk programs ask for |
| 21115, 21116 (TCP and UDP), 21118 | `hbbs` |
| 21117, 21119 | `hbbr` |
| `RELAY` | Public address of `hbbr` |
| `ALWAYS_USE_RELAY=Y` | Never connect the computers directly |

A Route carries only web traffic: these ports need a LoadBalancer or NodePort Service.
