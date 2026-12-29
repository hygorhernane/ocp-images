# gitea 28

Gitea 28.5.0, the self-hosted Git service, on Red Hat's hardened `git` image (Red Hat Hardened Images). It's the
official Gitea binary, checked against its published checksum and the Gitea release signature, plus GnuPG for
commit signing. Gitea's own SSH and LFS servers are used, so there's no OpenSSH. No package manager; runs as any
UID with a read-only root. Red Hat's git image keeps bash, which git and Gitea's repository hooks need.

## Volumes and ports

| Path / port | What |
|---|---|
| `/var/lib/gitea` | All state: `custom/conf/app.ini`, repositories, LFS, attachments, avatars, SSH host keys, SQLite if used |
| `/tmp` | Must be writable (emptyDir) |
| 3000 | HTTP (put a Route in front) |
| 2222 | Gitea's built-in SSH server |

## Configuration

Any setting can be given as `GITEA__<SECTION>__<KEY>`, or `GITEA__<SECTION>__<KEY>__FILE` to read it from a
mounted Secret. The entrypoint writes them into `app.ini` at each start (`gitea config edit-ini --apply-env`), and
sets `RUN_USER` to the UID the pod runs as. Defaults are in [rootfs/etc/gitea/app.ini](rootfs/etc/gitea/app.ini):
SQLite, offline mode, console logs, SSH on 2222, LFS on, metrics off.

For production, set at least:

| Variable | Example |
|---|---|
| `GITEA__database__DB_TYPE`, `__HOST`, `__NAME`, `__USER`, `__PASSWD__FILE` | `postgres`, `gitea-db:5432`, ... |
| `GITEA__security__INSTALL_LOCK` | `true` (skips the web installer) |
| `GITEA__security__SECRET_KEY__FILE`, `GITEA__security__INTERNAL_TOKEN__FILE` | Secret files |
| `GITEA__server__ROOT_URL` | `https://git.example.com/` |
| `GITEA__server__SSH_DOMAIN`, `GITEA__server__SSH_PORT` | the host and port users clone from |
| `GITEA__metrics__ENABLED`, `GITEA__metrics__TOKEN__FILE` | turn on Prometheus metrics, protected by a token |

Admin user, after the first start:

```sh
oc exec deploy/gitea -- gitea-entrypoint admin user create --username admin --password '...' --email admin@example.com --admin
```

## Tested

Locally (random UID, read-only root, no capabilities) and on OpenShift under `restricted-v2`, with PostgreSQL 18:
health check, admin user, repository through the API, push over HTTPS through the Route, clone and push over
Gitea's SSH server, web UI.
