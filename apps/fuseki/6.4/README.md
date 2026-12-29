# fuseki 6.4

Apache Jena Fuseki 6.4.0, database and SPARQL server for linked open data, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

**Without a `shiro.ini` of your own, only the pod itself may administer it, but everybody may change the data** of a dataset that allows updates. Mount one with accounts, or put a NetworkPolicy around it.

| Path / port / variable | What |
|---|---|
| `/fuseki` | Datasets and settings: needs a volume |
| `/fuseki/shiro.ini` | Accounts and rights |
| 3030 | Web page, `/$/ping`, `/<dataset>/sparql`, `/<dataset>/update`, `/<dataset>/data` |
