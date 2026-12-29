# dgraph 25.5

Dgraph 25.5.2, graph database with GraphQL. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

Two programs from the same image: `zero` keeps the order, `alpha` (default) holds the data. For a small one put both in one pod, each with its own volume.

| Path / port / variable | What |
|---|---|
| `/dgraph` | Data: needs a volume |
| 8080, 9080 | `alpha`: HTTP (`/graphql`, `/query`, `/health`), gRPC |
| 5080, 6080 | `zero`: `args: [zero, --my=zero:5080]` |
| `--acl=secret-file=/etc/dgraph/hmac` | Argument: accounts and rights. Without it, anyone who reaches the port can read everything |
| `--security=whitelist=10.128.0.0/14` | Argument: who may change the schema |
