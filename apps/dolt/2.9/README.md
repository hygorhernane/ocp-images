# dolt 2.9

Dolt 2.9.1, MySQL-compatible database with Git-style versions. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Set the `root` password before the first start; it applies only then.

| Path / port / variable | What |
|---|---|
| `/var/lib/dolt` | Databases, users and settings: needs a volume |
| 3306 | MySQL protocol |
| `DOLT_ROOT_PASSWORD`, `DOLT_ROOT_HOST` | Password of `root`, and `%` to let it log in from other pods |

Versions are SQL calls: `CALL DOLT_COMMIT('-Am', 'message')`, `SELECT * FROM dolt_log`.
