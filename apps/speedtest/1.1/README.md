# speedtest 1.1

LibreSpeed 1.1.7, measures the speed of the internet connection. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

A test page for schools and offices, on your own server. Results are not kept: visitors' addresses stay out of any database.

| Path / port / variable | What |
|---|---|
| `/etc/speedtest/settings.toml` | Settings: mount your own to keep results in PostgreSQL |
| 8989 | Web page |

It measures the way to this pod. The router of the cluster is part of that way, so a slow router gives a low number.
