# zitadel 4.23

ZITADEL 4.23.2, identity platform: single sign-on, OIDC, SAML, passkeys. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Needs PostgreSQL. `start-from-init` creates the schema and the first organization, then serves; it is safe at every start.

| Port / variable | What |
|---|---|
| 8080 | Web console, API, OIDC and SAML (`/debug/healthz`, `/debug/ready`) |
| `ZITADEL_MASTERKEY` | 32 characters, encrypts the secrets in the database: never lose it |
| `ZITADEL_DATABASE_POSTGRES_HOST`, `_PORT`, `_DATABASE`, `_USER_USERNAME`, `_USER_PASSWORD`, `_USER_SSL_MODE`, `_ADMIN_...` | Database; the admin user creates the other one |
| `ZITADEL_EXTERNALDOMAIN`, `ZITADEL_EXTERNALPORT`, `ZITADEL_EXTERNALSECURE` | Public address, for example `sso.example.com`, `443`, `true` |
| `ZITADEL_DEFAULTINSTANCE_FEATURES_LOGINV2_REQUIRED` | Set `false` for the built-in login page; the new login page is a separate Node.js app that is not in this image |
