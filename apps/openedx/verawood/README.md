# openedx verawood

Open edX, release Verawood.2 (`release/verawood.2`), on Red Hat's hardened Python 3.12. Built from the checked source with the project's own lock files, all translations, and newer versions of libraries with known holes (`security.txt`). No shell and no package manager; runs as any UID with a read-only root (`/tmp` must be writable).

One image, started in different ways:

| Command | What |
|---|---|
| `lms` | The learning site, on 8000. The default |
| `studio` | The course editor's server, on 8000 |
| `lms-worker`, `studio-worker` | Background jobs. Health check: `openedx alive` |
| `setup`, `setup --demo` | First installation and every update: tables, search indexes, the sign-in between Studio and the LMS, the first administrator. Can run again at any time. `--demo` adds a small course |
| `wait` | Ends when the setup with the same `OPENEDX_SETUP_ID` has finished. For the first container of the other pods |
| `manage lms ...`, `manage cms ...` | Open edX's own administration commands |

The newer pages (sign-in, dashboard, courses, course editor) are in the image [openedx-mfe](../../openedx-mfe/verawood). The Helm chart [openedx](https://github.com/hygorhernane/ocp-charts/tree/main/charts/openedx) puts everything together.

## Settings

Every variable also works as `NAME_FILE`, the path of a file with the value. There are no default passwords: the image does not start without them.

| Variable | What |
|---|---|
| `OPENEDX_LMS_URL`, `OPENEDX_STUDIO_URL`, `OPENEDX_APPS_URL` | The three public addresses. Their closest common parent gets the sign-in cookies (or `OPENEDX_COOKIE_DOMAIN`) |
| `OPENEDX_SECRET_KEY` | 50 characters or more, the same in every container |
| `OPENEDX_JWT_PRIVATE_KEY` | RSA key (PEM) that signs the passes between the parts |
| `OPENEDX_CONTACT_EMAIL`, `OPENEDX_PLATFORM_NAME`, `OPENEDX_LANGUAGE`, `OPENEDX_CONTACT_ADDRESS`, `OPENEDX_FROM_EMAIL` | About the site |
| `OPENEDX_LMS_INTERNAL_URL`, `OPENEDX_INTERNAL_HOSTS` | Address of the LMS inside the cluster, and more names to answer to |
| `OPENEDX_REGISTRATION`, `OPENEDX_SKIP_EMAIL_VERIFICATION` | `false`: strangers cannot make an account; new accounts must confirm their address |
| `OPENEDX_OUTSIDE_HOSTS` | Other companies' servers that browsers may load something from, such as `https://www.youtube.com`. Several with commas, `*` for all. Empty: none |
| `OPENEDX_DB_HOST`, `_PORT`, `_NAME`, `_USER`, `_PASSWORD`, `_TLS` (`off`, `require`, `verify`), `_TLS_CA` | MariaDB 10.11 or later, or MySQL 8.4 |
| `OPENEDX_MONGODB_HOST`, `_PORT`, `_NAME`, `_USER`, `_PASSWORD`, `_AUTH_DB`, `_REPLICA_SET`, `_TLS`, `_TLS_CA` | MongoDB 7.0 or later |
| `OPENEDX_REDIS_HOST`, `_PORT`, `_USER`, `_PASSWORD`, `_QUEUE_DB`, `_CACHE_DB` | Valkey or Redis |
| `OPENEDX_MEILISEARCH_URL`, `_PREFIX`, and `_MASTER_KEY` or `_KEY` with `_KEY_UID` | Meilisearch. With the master key, `setup` makes a key for these indexes only. For a key of your own give its ID too |
| `OPENEDX_SMTP_HOST`, `_PORT`, `_SECURITY` (`none`, `starttls`, `tls`), `_USER`, `_PASSWORD` | Mail server; without one, no e-mail is sent |
| `OPENEDX_ADMIN_USER`, `_EMAIL`, `_PASSWORD` | For `setup`: the first administrator |
| `OPENEDX_WORKERS`, `OPENEDX_WORKER_MAX_MB`, `OPENEDX_WORKER_QUEUES` | Processes, their largest size, and which queues a worker takes |
| `OPENEDX_METRICS` | `true`: numbers for Prometheus on 9090 (LMS and Studio) |
| `OPENEDX_ACCESS_LOG`, `OPENEDX_LOG_LEVEL`, `OPENEDX_TRACKING_LOG` | Logs. The last one writes what every learner does and is off |
| `OPENEDX_EXTRA_SETTINGS_FILE`, `_LMS_FILE`, `_STUDIO_FILE` | YAML files with Open edX's own setting names. Several with commas |

`/var/lib/openedx` needs a volume that the LMS, Studio and the workers share. `media` is served to visitors; `private` (grade reports, exports) only through Open edX, to the people who may see it.

## Differences from other builds

- **Nothing from other companies.** Open edX normally loads its formulas (MathJax), fonts, icons and some scripts from jsDelivr, cdnjs and Google, and its older Studio pages call Hotjar and Beamer even without an account there. Here the files are in the image (`external.txt` lists them with checksums; their licences are next to them in `/opt/openedx/static/external`), Hotjar and Beamer need an ID, and a content policy tells browsers to load from this site only. Videos and pictures of other sites inside a course need `OPENEDX_OUTSIDE_HOSTS`.
- **No usage report** to the Open edX project, and no banner that asks for it (`SURVEY_REPORT_ENABLE`).
- **The structure of courses** is kept in `private`, not under the public `/media`.
- **Database:** made for MariaDB as well. The packages' own steps for MariaDB have two mistakes; `setup` works around them.
- **Problems that run Python** written by course authors are switched off. They need a sandbox (codejail) that this image does not have.
- **The forum** is part of the LMS and keeps its posts in the main database.
- **Themes:** none. `/opt/openedx/themes` is empty and can be filled in an image built on this one.

Licence: Open edX is AGPL-3.0. The settings in `rootfs/` import its code, so they are AGPL-3.0 too (see the headers). The rest of this folder is Apache-2.0 like the repository.
