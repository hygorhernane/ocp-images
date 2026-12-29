# cryptpad 2026.10

CryptPad (end-to-end encrypted documents) on Red Hat's Node.js 22 minimal image (UBI 10). Source is the release
tag, checked against its commit; npm packages come from the lockfile. Ports 3000 (main origin and websocket) and
3001 (sandbox origin). Code read-only; data and the pages CryptPad builds for your address at each start are in
`/var/cryptpad`. Any UID.

| Variable | Use |
|---|---|
| `CRYPTPAD_ORIGIN` | Main address, e.g. `https://pad.example.org` (required) |
| `CRYPTPAD_SANDBOX_ORIGIN` | A second, different address, e.g. `https://pad-sandbox.example.org` (required) |
| `CRYPTPAD_ADMIN_KEYS` | Admin public keys, comma-separated |
| `CRYPTPAD_MAX_UPLOAD_MB`, `CRYPTPAD_LOG_LEVEL` | Optional |

Or mount your own `config.js` and `infra.js` in `/etc/cryptpad`. On OpenShift: two Routes to ports 3000 and 3001.
