# openrefine 3.10

OpenRefine 3.10.1, cleans and converts tables: good before publishing open data, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

**It has no accounts:** whoever reaches the page can do everything, also run Python in the pod. Put a sign-in in front (`oauth2-proxy`) and a NetworkPolicy around it, or use `oc port-forward`. It is made for one person at a time.

| Path / port | What |
|---|---|
| `/data` | Projects: needs a volume |
| 3333 | Web page |
