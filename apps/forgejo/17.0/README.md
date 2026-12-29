# forgejo 17.0

Forgejo 17.0.5, the project's own binary (checked against its checksum) on Red Hat's hardened git image. No package manager; runs as any UID with a read-only root (`/tmp` must be writable).

| Path / port / variable | What |
|---|---|
| `/var/lib/forgejo` | Settings, repositories, LFS, SQLite: needs a volume |
| 3000, 2222 | Web (`/api/healthz`), SSH |
| `FORGEJO__section__KEY` | Any setting of `app.ini`: `FORGEJO__database__DB_TYPE=postgres`, `FORGEJO__server__ROOT_URL=https://git.example.com/`. In a section's name `_0X2E_` is a dot and `_0X2D_` a dash |
| `FORGEJO__section__KEY__FILE` | The same, read from a file (a mounted Secret) |

First administrator: `oc exec deploy/forgejo -- forgejo admin user create --admin --username ... --random-password --email ... --config /var/lib/forgejo/custom/conf/app.ini`.
