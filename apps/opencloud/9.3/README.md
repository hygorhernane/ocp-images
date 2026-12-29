# opencloud 9.3

OpenCloud 9.3.0, file storage and sharing without a database. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Run `opencloud init --insecure true` once, as an init container with the same volumes: it writes the settings with random keys and leaves existing ones alone.

| Path / port / variable | What |
|---|---|
| `/etc/opencloud` | Settings with the keys of the parts: needs a volume, and a backup |
| `/var/lib/opencloud` | Files and accounts: needs a volume |
| 9200 | Web page, WebDAV and API |
| `OC_URL` | Public address, always `https://` |
| `PROXY_TLS` | `false` when the Route ends TLS; else OpenCloud makes its own certificate |
| `IDM_ADMIN_PASSWORD` | Password of `admin`, read by the first start |
| `OC_OIDC_ISSUER` | Sign-in with Keycloak or another server instead of the built-in one |
