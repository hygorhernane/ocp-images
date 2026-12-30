# openproject 18.0

OpenProject 18 (Community edition) on Red Hat's hardened Ruby 4.0. One image runs the
web server (Puma, port 8080) and the background worker (GoodJob), like upstream's "slim" image; the BIM/3D
converters are left out. Code read-only; attachments in `/var/openproject/assets`; Rails' tmp in `/tmp`. Any UID.

| Command | Runs |
|---|---|
| `./docker/prod/web` (default) | the web server |
| `./docker/prod/worker` | background jobs (mail, notifications, text extraction); run at least one |
| `./docker/prod/seeder` | creates or migrates the database, then loads default data; run as a Job on install and upgrade |

Main settings (OpenProject's own variables; `SECRET_KEY_BASE` and `DATABASE_URL` also read `<NAME>_FILE`):

| Variable | Use |
|---|---|
| `DATABASE_URL` | `postgres://user:pass@host/db` (PostgreSQL 16 or newer; the client for backups is version 19) |
| `SECRET_KEY_BASE` | long random value, same in every pod |
| `OPENPROJECT_HOST__NAME`, `OPENPROJECT_HTTPS` | public host name; `true` behind an https Route |
| `OPENPROJECT_RAILS__CACHE__STORE`, `OPENPROJECT_CACHE__MEMCACHE__SERVER` | `memcache` and `host:11211` when running more than one pod |
| `OPENPROJECT_SEED__ADMIN__USER__PASSWORD` | first admin password (seeder) |
| `OPENPROJECT_COLLABORATIVE__EDITING__HOCUSPOCUS__URL`, `..._SECRET` | the public `wss://` address of [openproject-hocuspocus](../../openproject-hocuspocus/18.0) and its shared secret |

More than one pod needs a shared cache (memcached) and the attachments folder on a shared (RWX) volume or S3.
`TMPDIR` is `/tmp/ruby-tmp`: Ruby refuses a world-writable `/tmp` without the sticky bit, which is what a Kubernetes
`emptyDir` is.
