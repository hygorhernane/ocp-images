# zot 2.1

zot 2.1.24, OCI container registry with web page. It's the project's own release program, checked against its published checksum, on Red Hat's minimal hardened base. No shell, no package manager; runs as any UID with a read-only root.

The default configuration has no login: mount your own `/etc/zot/config.json` with `http.auth` (htpasswd, LDAP or OIDC) before you open it to others.

| Path / port | What |
|---|---|
| `/var/lib/registry` | Images: needs a volume (S3 is possible in the configuration) |
| `/etc/zot/config.json` | Configuration |
| 5000 | Registry (`/v2/`), web page, `/livez`, `/readyz`, `/metrics` |
