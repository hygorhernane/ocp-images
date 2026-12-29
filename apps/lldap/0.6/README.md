# lldap 0.6

LLDAP 0.6.4, small LDAP directory with a web page for users and groups. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

A read-mostly directory for sign-in in other apps (Nextcloud, GLPI, Keycloak and so on).

| Path / port / variable | What |
|---|---|
| `/data` | SQLite database: needs a volume |
| 3890, 17170 | LDAP, web page (`/health`) |
| `LLDAP_LDAP_BASE_DN` | For example `dc=example,dc=com` |
| `LLDAP_LDAP_USER_PASS` | Password of `admin` at the first start |
| `LLDAP_JWT_SECRET`, `LLDAP_KEY_SEED` | Random strings: the seed must never change, or all passwords stop working |
| `LLDAP_DATABASE_URL` | `postgres://...` or `mysql://...` instead of SQLite |
