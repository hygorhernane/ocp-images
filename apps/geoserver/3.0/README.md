# geoserver 3.0

GeoServer 3.0.3, publishes maps and geographic data: WMS, WFS, WCS, WMTS, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

First login: `admin` / `geoserver`. Change it at once, also the root password in *Security*: everybody knows them.

| Path / port / variable | What |
|---|---|
| `/var/geoserver` | GeoServer's data folder (`GEOSERVER_DATA_DIR`): settings, styles, files. Needs a volume; the first start fills an empty one |
| 8080 | `/geoserver/web/` (administration), `/geoserver/ows` (map services), `/geoserver/rest` |
| `PROXY_BASE_URL` | Public address, for example `https://maps.example.com/geoserver` |
| `GEOSERVER_CSRF_WHITELIST` | Public host name: the administration pages refuse forms without it |

PostGIS is included. Other extensions: put their jars into `/opt/geoserver/webapps/geoserver/WEB-INF/lib` in an image of your own. Several replicas need the JDBC or Hazelcast extensions.
