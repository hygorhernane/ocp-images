# wiremock 3.13

WireMock 3.13.3, mock server for HTTP APIs, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Path / port | What |
|---|---|
| `/home/wiremock` | `mappings/` and `__files/`: mount them from a ConfigMap, or create stubs through the API |
| 8080 | Mocked API; administration under `/__admin` (`/__admin/health`) |
