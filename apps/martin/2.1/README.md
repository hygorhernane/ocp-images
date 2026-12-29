# martin 2.1

Martin 2.1.0, map tile server for PostGIS, MBTiles and PMTiles. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Finds the tables and functions of a PostGIS database by itself and serves them as vector tiles.

| Path / port / variable | What |
|---|---|
| First argument | `postgres://user:password@host/gis`. In a pod: `args: ["--listen-addresses", "0.0.0.0:3000", "$(DATABASE_URL)"]` with `DATABASE_URL` from a Secret |
| `/tiles` | Folder for `.mbtiles` and `.pmtiles` files: give `/tiles` as an argument |
| `--config` | A configuration file for more: fonts, icons, which tables to show |
| 3000 | `/catalog`, tiles (`/<source>/{z}/{x}/{y}`), `/health` |
