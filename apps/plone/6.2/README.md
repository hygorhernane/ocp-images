# plone 6.2

The backend of Plone 6.2.4 (installed with Plone's own list of tested versions, whose checksum is checked) on Red Hat's hardened Python 3.13, with RelStorage for PostgreSQL and `pdftotext`, so that the search finds the text of PDF files. No shell. Runs as any UID with a read-only root (`/tmp` must be writable). The website is the image `plone-frontend`.

| Path / port / variable | What |
|---|---|
| 8080 | Plone: the API and the classic pages; `/ok` tells if it works |
| `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD`, `PGSSLMODE` | PostgreSQL for pages, users and files |
| `/var/lib/plone` | Without `PGHOST`: the content, in files. Needs a volume, and allows one container only |
| `CREATE_SITE=true`, `SITE_ID`, `SITE_TITLE`, `SITE_LANGUAGE`, `SITE_TIMEZONE`, `SITE_EXAMPLE_CONTENT` | Makes a site when there is none |
| `ADMIN_USER`, `ADMIN_PASSWORD`, `ADMIN_EMAIL` | Its administrator |
| `THREADS`, `MAX_REQUEST_MB`, `STOP_SECONDS`, `ACCESS_LOG` | The web server |
| `/etc/plone/zope-extra.conf` | More lines for Zope's configuration |

Any variable can be read from a file with `_FILE` at the end of its name. Commands: `start` (default), `create-site`, `upgrade`, `pack` (removes states older than `PACK_DAYS`), `addzopeuser`, `run <script>`.

Add-ons: build an image `FROM` this one that installs them with `pip`.
