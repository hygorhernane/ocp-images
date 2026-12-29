# semaphore 2.20

Semaphore UI 2.20.26 (community edition), the project's own binary (checked against its checksum) with ansible-core 2.22, OpenTofu, git and the SSH client, on Red Hat's hardened Python 3.13. No package manager; runs as any UID with a read-only root (`/tmp` must be writable and big enough for your repositories).

Collections and roles come from your repository's `requirements.yml`: Semaphore installs them before each run. SSH with a password isn't possible (`sshpass` isn't included): use keys.

| Port / variable | What |
|---|---|
| 3000 | Web page (`/api/ping`) |
| `SEMAPHORE_DB_DIALECT` | `postgres` (default), `mysql` or `sqlite`, with `SEMAPHORE_DB_HOST` (`host:port`), `SEMAPHORE_DB_USER`, `SEMAPHORE_DB_PASS`, `SEMAPHORE_DB` |
| `SEMAPHORE_ACCESS_KEY_ENCRYPTION`, `SEMAPHORE_COOKIE_HASH`, `SEMAPHORE_COOKIE_ENCRYPTION` | 32 random bytes in base64 each: keep the first, it encrypts the saved keys |
| `SEMAPHORE_WEB_ROOT` | Public address |

First administrator, once: `semaphore user add --no-config --admin --login admin --name Admin --email admin@example.com --password ...`.
