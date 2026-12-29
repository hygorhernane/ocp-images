# mapproxy 8.1

MapProxy 8.1.1, keeps copies of map pictures and makes slow map servers fast, on Red Hat's hardened Python 3.13. It's the project's own package, checked against its checksum; the other packages have fixed versions. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

It stands in front of a WMS or tile server (GeoServer, MapServer, another organisation's) and gives WMS, WMTS, TMS and tiles in the projections you choose.

| Path / port / variable | What |
|---|---|
| `/etc/mapproxy/mapproxy.yaml` | Layers, sources, copies: mount it from a ConfigMap. The image brings an example that draws a test grid |
| `/var/mapproxy` | The copies: a volume. Without one they are gone at a restart |
| 8080 | `/demo/` shows all layers; `/service?` WMS, `/wmts/`, `/tiles/` |
| `GUNICORN_CMD_ARGS` | More workers, for example |

Fill the copies beforehand with a Job of the same image: `mapproxy-seed -f /etc/mapproxy/mapproxy.yaml -s /etc/mapproxy/seed.yaml`. After a change of the settings restart the pod.
