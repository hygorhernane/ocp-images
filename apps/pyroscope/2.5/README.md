# pyroscope 2.5

Pyroscope 2.5.1, shows which part of a program uses the processor and the memory. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Programs send their profiles with a Pyroscope library or Grafana Alloy. It measures itself too, so the page shows something at once. The usage report to the makers is switched off.

| Path / port / variable | What |
|---|---|
| `/var/lib/pyroscope` | Profiles: needs a volume |
| 4040 | Web page and API; `/ready`, `/metrics` |
| `-config.file` | Argument: settings from a file, for example to store in S3 |
