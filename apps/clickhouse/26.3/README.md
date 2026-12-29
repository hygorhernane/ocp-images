# clickhouse 26.3

ClickHouse 26.3.87.14, column database for analytics (26.3 LTS). It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

The server, client, Keeper and local tools in one program.

| Path / port / variable | What |
|---|---|
| `/var/lib/clickhouse` | Data: needs a volume |
| `/etc/clickhouse-server/config.d`, `users.d` | Mount your own XML or YAML files here |
| 8123, 9000, 9363 | HTTP (`/ping`), native protocol, `/metrics` |
| `CLICKHOUSE_PASSWORD` | Password of the `default` user, from a Secret: the server does not start without it |

ClickHouse Keeper: `clickhouse keeper --config-file=/etc/clickhouse-keeper/keeper_config.xml`.
