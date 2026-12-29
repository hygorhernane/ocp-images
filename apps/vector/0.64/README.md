# vector 0.64

Vector 0.64.0, collects, changes and forwards logs and metrics. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port / variable | What |
|---|---|
| `/etc/vector/vector.yaml` | Settings: mount your own. The one in the image shows Vector's own numbers |
| `/var/lib/vector` | What waits to be sent: a volume keeps it across restarts |
| 9598 | `/metrics` |

OpenShift's log collector is Vector too. Use this image to receive logs from outside the cluster or to change them on the way.
