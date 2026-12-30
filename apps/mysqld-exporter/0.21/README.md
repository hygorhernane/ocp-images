# mysqld-exporter 0.21

mysqld_exporter 0.21.0, Prometheus metrics of MySQL and MariaDB. It's built from the project's source (checked against its checksum) with a current Go, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Port / variable | What |
|---|---|
| 9104 | `/metrics` |
| `MYSQLD_EXPORTER_PASSWORD` | Password; give `--mysqld.address=host:3306 --mysqld.username=exporter` as arguments |
| `--config.my-cnf=/etc/exporter/my.cnf` | Or a mounted `my.cnf` with user and password |

The user needs `PROCESS`, `REPLICATION CLIENT` (MariaDB: also `SLAVE MONITOR`) and `SELECT`.
