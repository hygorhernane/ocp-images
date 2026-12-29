# hydra 26.2

Ory Hydra 26.2.0, OAuth 2 and OpenID Connect server for apps that have their own accounts. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

It signs tokens, but has no accounts or sign-in page: another program (Kratos, or your app) does that. Prepare the database first, and after each new version: `hydra migrate sql up -e --yes`.

| Port / variable | What |
|---|---|
| 4444 | For everybody: `/oauth2/...`, `/.well-known/openid-configuration` |
| 4445 | **Administration without a password:** never on a Route, and a NetworkPolicy around it |
| `DSN` | `postgres://user:password@host:5432/db`; also MySQL |
| `SECRETS_SYSTEM` | Random string of 16 characters or more: keep it |
| `URLS_SELF_ISSUER`, `URLS_LOGIN`, `URLS_CONSENT` | Public address, and the pages that sign people in |
| `SERVE_TLS_ALLOW_TERMINATION_FROM` | Addresses of the router, because the Route ends TLS |
