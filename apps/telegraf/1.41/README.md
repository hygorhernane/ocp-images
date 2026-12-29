# telegraf 1.41

Telegraf 1.41.0, collects measurements from hundreds of kinds of sources. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port / variable | What |
|---|---|
| `/etc/telegraf/telegraf.conf` | Settings. The one in the image shows Telegraf's own numbers |
| `/etc/telegraf/telegraf.d` | More files, for example one for each source |
| 9273 | `/metrics` for Prometheus |

`${NAME}` in a file takes the variable of the container: use it for passwords. Sources that need another program (`exec`, `snmpwalk`, `smartctl`) don't work: there is only Telegraf in the image.
