# pygeoapi 0.25

pygeoapi 0.25.0, which publishes geographic data with the new OGC API standards (Features, Records, Tiles, Processes, EDR), on Red Hat's hardened Python 3.13. It's the project's own package, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Path / port / variable | What |
|---|---|
| `/etc/pygeoapi/config.yml` | The settings and the list of collections: mount it from a ConfigMap. Without it a page without data opens |
| 8080 | Web page and API (`/collections`, `/openapi`, `/conformance`) |
| `PYGEOAPI_URL` | Public address, for the settings the image brings |
| `GUNICORN_CMD_ARGS` | Workers and the like |

`${NAME}` in the settings file is replaced by the variable of the container: use it for passwords. In the image: files (GeoJSON, CSV, GeoTIFF), PostgreSQL with PostGIS, Elasticsearch and OpenSearch. Not in the image: GDAL's own readers, Oracle, NetCDF and Zarr.
