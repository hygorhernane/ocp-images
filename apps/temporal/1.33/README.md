# temporal 1.33

Temporal 1.33.0, durable workflow engine. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The server and its database tools (`temporal-sql-tool`, `temporal-cassandra-tool`, `temporal-elasticsearch-tool`, `tdbg`). Needs PostgreSQL, MySQL 8 or Cassandra. Create the schema first, in an init container or a Job, for both `temporal` and `temporal_visibility`:

```sh
temporal-sql-tool --plugin postgres12 --ep $HOST -p 5432 -u $USER --pw $PASSWORD --db temporal setup-schema -v 0.0
temporal-sql-tool --plugin postgres12 --ep $HOST -p 5432 -u $USER --pw $PASSWORD --db temporal update-schema --schema-name postgresql/v12/temporal
```

| Port / variable | What |
|---|---|
| 7233, 7243 | gRPC and HTTP API |
| `DB`, `POSTGRES_SEEDS`, `DB_PORT`, `POSTGRES_USER`, `POSTGRES_PWD`, `DBNAME`, `VISIBILITY_DBNAME` | Database (`postgres12`) |
| `TEMPORAL_BROADCAST_ADDRESS` | The pod's IP when you run several pods |
| `TEMPORAL_SERVICES` | Run only some of `frontend`, `history`, `matching`, `worker` in a pod |
| `NUM_HISTORY_SHARDS` | Fixed at the first start; 4 is for tests, use 512 in production |

The API has no login by default (`--allow-no-auth`): keep it inside the cluster, or set `TEMPORAL_AUTH_AUTHORIZER` and the JWT variables.
