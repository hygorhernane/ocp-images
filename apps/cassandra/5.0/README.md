# cassandra 5.0

Apache Cassandra 5.0.9, the project's own binary release (checked against its checksum) on Red Hat's UBI 9 OpenJDK 17 runtime: Cassandra 5.0 supports Java 11 and 17 only. `cqlsh` and `nodetool` are included. Runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Login is on by default. Change the first user (`cassandra` / `cassandra`) right after the installation: create your own superuser and drop it.

| Path / port / variable | What |
|---|---|
| `/var/lib/cassandra` | Data, commit log, hints: needs a volume |
| 9042, 7000 | CQL clients, cluster traffic |
| `CASSANDRA_CLUSTER_NAME`, `CASSANDRA_SEEDS` | Cluster name and the first nodes (`cassandra-0.cassandra`) |
| `CASSANDRA_DC`, `CASSANDRA_RACK` | Data centre and rack |
| `CASSANDRA_AUTHENTICATOR`, `CASSANDRA_AUTHORIZER` | `PasswordAuthenticator` and `CassandraAuthorizer` by default |
| `MAX_HEAP_SIZE` | Java memory, for example `4G` (about a quarter to half of the pod's memory) |
| `/etc/cassandra` | Mount your own `cassandra.yaml` and other files here; they replace the defaults |

Probes: `nodetool status` is slow; use a TCP check on 9042.
