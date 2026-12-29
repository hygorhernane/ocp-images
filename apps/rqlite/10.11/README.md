# rqlite 10.11

rqlite 10.11.1, small database: SQLite with copies on several servers. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

The image starts one server for itself. For three, use a StatefulSet and give each pod its own name in `-http-adv-addr` and `-raft-adv-addr`, with `-bootstrap-expect=3` and `-disco-mode=dns`.

| Path / port / variable | What |
|---|---|
| `/rqlite/file` | Data: needs a volume |
| 4001, 4002 | API (`/db/execute`, `/db/query`, `/readyz`), the other servers |
| `-auth=/etc/rqlite/users.json` | Argument: users and rights. Without it, anyone who reaches the port can do everything |

`rqlite` is the command line client.
