# zookeeper 3.9

Apache ZooKeeper 3.9.7, coordination service for distributed apps, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

One server by default. For a cluster use a StatefulSet and give every pod the same `ZOO_SERVERS`; the pod's number becomes its id.

| Path / port / variable | What |
|---|---|
| `/data`, `/datalog` | Snapshots and transaction log: need volumes |
| 2181, 2888, 3888 | Clients, peers, election |
| 8080, 7000 | Administration (`/commands/ruok`), Prometheus `/metrics` |
| `ZOO_SERVERS` | `server.1=zk-0.zk:2888:3888;2181 server.2=zk-1.zk:2888:3888;2181 server.3=...` |
| `ZOO_CFG` | Path of your own mounted `zoo.cfg` instead |
