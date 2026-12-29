# graphhopper 11

GraphHopper 11.2, finds the way by car, bicycle or on foot, from OpenStreetMap, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Routes for ambulances, inspections or deliveries, without sending addresses to another company. The first start reads the map and can take minutes; later ones use the result on the volume.

| Path / port / variable | What |
|---|---|
| `/data/map.osm.pbf` | The map, for example from <https://download.geofabrik.de>: put it on the volume |
| `/data/graph` | What GraphHopper makes of it. Delete it after a new map |
| `/etc/graphhopper/config.yml` | Settings: car, bicycle and on foot in the image |
| 8989, 8990 | Web page and API (`/route`, `/isochrone`, `/health`), administration |
