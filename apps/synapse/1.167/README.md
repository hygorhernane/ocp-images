# synapse 1.167

Synapse, the Matrix homeserver, on UBI 10 minimal with Python 3.12, installed from PyPI with PostgreSQL, Redis
(workers), OIDC/JWT login, URL previews and user search. The exact package list is in
`/opt/synapse/requirements.lock`. Client API on 8008; data (signing key, media) in `/data`. Any UID, read-only root.

| Command | Runs |
|---|---|
| `run` (default) | Synapse with `/data/homeserver.yaml`, then `/etc/synapse/conf.d`, then `$SYNAPSE_EXTRA_CONFIG_DIR` |
| `generate` | writes `homeserver.yaml` and a signing key for `$SYNAPSE_SERVER_NAME` (first start) |
| anything else | runs as a command, e.g. `register_new_matrix_user` |

Put only what you change (database, secrets, public URL) in a Secret mounted as the extra config folder. The
PostgreSQL database must use C collation: `createdb --lc-collate=C --lc-ctype=C --template=template0`.
