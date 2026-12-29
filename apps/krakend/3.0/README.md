# krakend 3.0

KrakenD 3.0.8, API gateway: one address in front of many services. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

Keeps nothing: every replica reads the same file. The usage report to the makers is switched off.

| Path / port / variable | What |
|---|---|
| `/etc/krakend/krakend.json` | The endpoints and the services behind them: mount it from a ConfigMap. The one in the image has none |
| 8080 | The API; `/__health` |
| `FC_ENABLE=1` | Lets the file use templates and variables |

`krakend check -c file.json` tests a file before you use it.
