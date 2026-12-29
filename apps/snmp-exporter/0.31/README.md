# snmp-exporter 0.31

SNMP exporter 0.31.0, Prometheus metrics of switches, printers and UPS over SNMP. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

| Path / port | What |
|---|---|
| `/etc/snmp-exporter/snmp.yml` | The project's own modules (`if_mib` and others). Mount your own for other devices or SNMPv3 users |
| 9116 | `/snmp?target=192.0.2.1&module=if_mib&auth=public_v2`, `/metrics` |
