# syncthing 2.2

Syncthing 2.2.0, keeps folders the same on several computers. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

**Set a user and password for the page at once** (*Actions, Settings, GUI*): until then, anyone who reaches it is the administrator.

| Path / port / variable | What |
|---|---|
| `/var/syncthing` | Settings, keys and the folders: needs a volume |
| 8384 | Web page and API; `/rest/noauth/health` |
| 22000 (TCP and UDP) | The other computers: needs a LoadBalancer or NodePort Service |
| `STGUIAPIKEY` | Key for the API |

The program never updates itself here: a new version is a new image.
