# odoo 20.0

Odoo 20.0 Community (LGPL-3: CRM, sales, invoicing, website, inventory, ...), on Red Hat's hardened Python 3.13
image (Red Hat Hardened Images).
- **Source:** the 20.0 branch at a pinned commit.
- **Python packages:** the exact versions Odoo pins in its `requirements.txt`, built in Red Hat's builder into a
  virtualenv.
- **PDF reports:** wkhtmltopdf 0.12.6.1 with patched Qt, the official RHEL 9 build, checksum pinned. Fonts: Noto
  Sans and Serif.
- No shell, no package manager; runs as any UID with a read-only root.

Odoo's Enterprise add-ons aren't included; they need Odoo's licence.

| Path / port | What |
|---|---|
| `/var/lib/odoo` | Filestore and sessions (persistent volume; ReadWriteMany to run several replicas) |
| `/tmp` | Writable |
| `/mnt/extra-addons` | Your own add-ons: mount them and add `,/mnt/extra-addons` to `addons_path` |
| 8069 | HTTP (and websocket with `workers = 0`) |
| 8072 | websocket (gevent) when `workers` > 0 |

## Configuration

- **Database:** libpq variables `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD` (from a Secret), `PGDATABASE`,
  `PGSSLMODE`.
- **Everything else:** Odoo's options on the command line. The defaults are in
  [rootfs/etc/odoo/odoo.conf](rootfs/etc/odoo/odoo.conf): listen on all interfaces, `proxy_mode` on, database
  manager off (`list_db = False`).
- **First install:** `odoo-bin -d odoo -i base --stop-after-init`, as a Job. Since Odoo 19, demo data is off by
  default. The web pods must start only after that Job finishes.
- **Web server:** `-d odoo --db-filter '^odoo$' --no-database-list`.
- **PDF reports:** set the system parameter `report.url` to `http://127.0.0.1:8069`. Without it, wkhtmltopdf fetches
  the report's styles through the public URL and the PDF comes out without them.
- **The admin password** is `admin` after the first install: change it at once, or set it in the install Job.

## Tested

Locally (random UID, read-only root, no capabilities) and on OpenShift under `restricted-v2`, with PostgreSQL 18,
through the Route:
- install Job;
- admin login over JSON-RPC;
- a contact created;
- the CRM app installed from the running server, and a lead created;
- a PDF report from wkhtmltopdf (82 pages, with the report's CSS and fonts);
- the database manager disabled.

`markdown2` (an optional package for Markdown in mail) isn't in Odoo's pinned list, so it isn't installed.
