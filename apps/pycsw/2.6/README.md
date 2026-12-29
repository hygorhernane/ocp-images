# pycsw 2.6

pycsw 2.6.3, catalogue of geographic data (CSW, OpenSearch, OAI-PMH), on Red Hat's hardened Python 3.13. It's the project's own source, checked against its checksum; the other packages have fixed versions. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The place where people and other catalogues look for the maps and datasets of an organisation; it follows INSPIRE and ISO 19115. Run `pycsw-setup` with the same image as an init container: it makes the table.

| Path / port / variable | What |
|---|---|
| 8080 | `/?service=CSW&version=2.0.2&request=GetCapabilities`; `/?mode=opensearch`, `/?mode=oaipmh` |
| `PYCSW_DATABASE` | `postgresql://user:password@host/name`, with the PostGIS extension for searches by place; or `sqlite:////var/pycsw/records.db` (the default), which searches by place on its own |
| `PYCSW_URL`, `PYCSW_TITLE`, `PYCSW_PROVIDER` | Public address, name of the catalogue, organisation |
| `/var/pycsw` | A volume, only for SQLite |
| `/etc/pycsw/pycsw.cfg` | All settings: mount your own over it; `${NAME}` is replaced by the variable |

Records are XML files, loaded with a Job of the same image: `pycsw-setup load /records`. Changes over the network (CSW-T) are off: pycsw only looks at the caller's address, which a visitor can invent.
