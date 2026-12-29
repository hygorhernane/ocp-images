# opentripplanner 2.10

OpenTripPlanner 2.10.0, plans trips by bus, train, bicycle and on foot, on Red Hat's hardened OpenJDK 25. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

For cities: it reads the timetable that the bus company publishes (GTFS) and the streets from OpenStreetMap.

1. Put the timetable (a `.zip` with `gtfs` in its name) and the streets (`.osm.pbf`) on the volume.
2. Build the graph with a Job: `args: [--build, --save, /var/opentripplanner]`. Repeat it when the timetable changes.
3. The Deployment then loads it (default).

| Path / port / variable | What |
|---|---|
| `/var/opentripplanner` | Timetable, streets, `graph.obj` and settings: needs a volume |
| 8080 | Web page, API (`/otp/transmodel/v3`, `/otp/gtfs/v1`), `/otp/` for the probes |

A large city needs several GB of memory for the build.
