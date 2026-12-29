# healthchecks 5.1

Healthchecks 5.1, which tells you when a backup or another planned job did not run, on Red Hat's hardened Python 3.13. It's the project's source, checked against its checksum, with its own pinned packages. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Each job calls its own address when it finishes. When the call doesn't come in time, Healthchecks sends mail or a chat message.

It needs four commands of the same image, each in its own container:

| Command | What |
|---|---|
| (default) | Web page and API on 8000 (`/api/v3/status/`) |
| `python manage.py sendalerts` | Sends the alerts: **without it nobody is told** |
| `python manage.py sendreports --loop` | Monthly reports and reminders |
| `python manage.py migrate` | Creates and updates the tables: before the first start and after each new version |

| Variable | What |
|---|---|
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | PostgreSQL (`DB=postgres` is set) |
| `SECRET_KEY` | Long random text, the same in every container |
| `SITE_ROOT`, `SITE_NAME`, `ALLOWED_HOSTS` | Public address, name, host names |
| `REGISTRATION_OPEN` | `False` after the first account |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, `DEFAULT_FROM_EMAIL` | Mail server |

`python manage.py createsuperuser` makes the administrator.
