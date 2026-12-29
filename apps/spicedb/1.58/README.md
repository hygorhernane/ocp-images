# spicedb 1.58

SpiceDB 1.58.0, database of permissions: who may do what with which object. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Needs PostgreSQL; prepare it first, and after each new version, as an init container or a Job: `spicedb datastore migrate head`. Without a database it keeps everything in memory.

| Port / variable | What |
|---|---|
| 50051, 8443, 9090 | gRPC, HTTP (`/healthz`), metrics |
| `SPICEDB_GRPC_PRESHARED_KEY` | Password of the callers (required) |
| `SPICEDB_DATASTORE_ENGINE=postgres`, `SPICEDB_DATASTORE_CONN_URI` | Database; also MySQL |
