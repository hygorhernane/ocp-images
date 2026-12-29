# meilisearch 1.60

Meilisearch 1.60.2, search engine for apps and sites (community edition). It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

Runs in production mode, so a master key is required.

| Path / port / variable | What |
|---|---|
| `/meili_data` | Indexes, dumps and snapshots: needs a volume |
| 7700 | API (`/health`) |
| `MEILI_MASTER_KEY` | At least 16 bytes, from a Secret |

Updating to another version: use `--experimental-dumpless-upgrade` or import a dump (see the Meilisearch documentation).
