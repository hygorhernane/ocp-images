# kratos 26.2

Ory Kratos 26.2.0, accounts and sign-in for your own apps. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Registration, sign-in, second factor and password reset as an API; your app shows the pages. Prepare the database first, and after each new version: `kratos migrate sql up -e --yes --config /etc/kratos/kratos.yml`.

| Path / port / variable | What |
|---|---|
| `/etc/kratos/kratos.yml` | Settings (required), with the schema that says what an account holds |
| 4433 | For everybody |
| 4434 | **Administration without a password:** never on a Route, and a NetworkPolicy around it |
| `DSN` | `postgres://user:password@host:5432/db`; also MySQL |
| `SECRETS_COOKIE`, `SECRETS_CIPHER` | Random strings: keep them |
