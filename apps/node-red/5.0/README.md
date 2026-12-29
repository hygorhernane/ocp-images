# node-red 5.0

Node-RED 5.0.12 (npm package, integrity checked) on Red Hat's hardened Node.js 24. npm stays in the image, because Node-RED installs palettes with it. Runs as any UID with a read-only root (`/tmp` must be writable).

| Path / port / variable | What |
|---|---|
| `/data` | Flows, credentials, installed palettes: needs a volume |
| 1880 | Editor and your HTTP endpoints |
| `NODE_RED_USERNAME`, `NODE_RED_PASSWORD_HASH` | Login for the editor: without them it is open. Make the hash with `node /opt/node-red/node_modules/node-red/red.js admin hash-pw` |
| `NODE_RED_CREDENTIAL_SECRET` | Encrypts the saved credentials: keep it |

For other settings mount your own file at `/etc/node-red/settings.js`. Run one replica.
