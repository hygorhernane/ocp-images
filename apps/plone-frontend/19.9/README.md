# plone-frontend 19.9

Volto 19.9.0, the website of Plone 6, built from its source with its own lock file, on Red Hat's hardened Node.js 24. Only the files that the server needs. No shell. Runs as any UID with a read-only root (`/tmp` must be writable).

| Port / variable | What |
|---|---|
| 3000 | The website; `/ok` tells if it works |
| `RAZZLE_INTERNAL_API_PATH` | Address of the backend for this container, for example `http://plone:8080/Plone` |
| `RAZZLE_API_PATH`, `RAZZLE_PUBLIC_URL` | Public address. A proxy must send `/++api++` and file downloads to the backend |
| `RAZZLE_BIND_ADDRESS` | Default: all addresses |
| `STOP_SECONDS` | How long started requests may take when the container stops (30) |

This is plain Volto. For a theme or add-ons, build your own Volto project and use it in place of this image.
