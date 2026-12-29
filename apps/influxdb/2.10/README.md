# influxdb 2.10

InfluxDB 2.10.3, time series database, version 2 with web page and Flux. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The first visit to the web page makes the first user, organization, bucket and token, so do it right after the installation (or send the same to `/api/v2/setup`).

| Path / port / variable | What |
|---|---|
| `/var/lib/influxdb2` | Data: needs a volume |
| 8086 | Web page, API, `/health`, `/metrics` |
| `INFLUXD_...` | Any option of `influxd` in capitals |
