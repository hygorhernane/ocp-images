# mattermost 11.7

Mattermost 11.7.18, team chat: the Team Edition from the extended support line, on Red Hat's hardened C runtime. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Needs PostgreSQL. The settings live in the database: set `MM_CONFIG` to the same connection string.

| Path / port / variable | What |
|---|---|
| `/var/lib/mattermost` | Files and plugins: a volume, shared when there are several pods, or use S3 for the files |
| 8065 | Web page and API (`/api/v4/system/ping`) |
| `MM_SQLSETTINGS_DATASOURCE`, `MM_CONFIG` | `postgres://user:password@host:5432/db?sslmode=disable` |
| `MM_SERVICESETTINGS_SITEURL` | Public address |
| `MM_EMAILSETTINGS_SMTPSERVER`, `…_SMTPPORT` | Mail server |
| `MM_…` | Every setting of `config.json`, for example `MM_TEAMSETTINGS_ENABLEOPENSERVER=true` |

The first person to sign up becomes the administrator. `mmctl` is in the image. Sign-in with Keycloak or LDAP and work with several servers at once belong to the paid editions; sign-in through GitLab is free.
