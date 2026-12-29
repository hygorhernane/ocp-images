# opensearch 3.10

OpenSearch 3.10.1, search and analytics engine, with its security, k-NN and SQL plugins, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

OpenShift needs no extra permission: start with `node.store.allow_mmap=false`, or raise `vm.max_map_count` with the Node Tuning Operator.

| Path / port / variable | What |
|---|---|
| `/usr/share/opensearch/data` | Indexes: needs a volume |
| `/usr/share/opensearch/config` | Mount your own `opensearch.yml`, certificates and `opensearch-security/` over it for production |
| 9200, 9300, 9600 | API, cluster traffic, performance analyzer |
| `discovery.type=single-node`, `cluster.name`, `node.name`, `discovery.seed_hosts`, `cluster.initial_cluster_manager_nodes` | Any OpenSearch setting, as a variable |
| `OPENSEARCH_JAVA_OPTS` | Memory, for example `-Xms2g -Xmx2g` |
| `OPENSEARCH_INITIAL_ADMIN_PASSWORD` | Demo certificates and the `admin` user, for tests |
| `DISABLE_SECURITY_PLUGIN` | `true`: plain HTTP without login |
