# trino 484

Trino 484, SQL over data lakes and many databases, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

One node (coordinator and worker) by default, with the `tpch`, `memory` and `jmx` catalogs. All of Trino's connectors are inside. The official Helm chart (trinodb/charts) works with this image: the same `/etc/trino` and `/data/trino`.

| Path / port | What |
|---|---|
| `/etc/trino` | Configuration; `catalog/*.properties` holds one file per data source: mount it from a Secret |
| `/data/trino` | Logs and spill files (an emptyDir is enough) |
| 8080 | API and web page (`/v1/info`) |

Try it: `oc exec deploy/trino -- trino --execute 'select count(*) from tpch.tiny.nation'`.
