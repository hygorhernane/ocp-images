# openproject-hocuspocus 18.0

OpenProject's real-time collaboration server for Documents (Hocuspocus and Yjs), from the OpenProject release tag,
on Red Hat's Node.js 24 minimal image (UBI 10). Websocket on port 1234; `GET /` answers for probes. Use the same
version as [openproject](../../openproject/18.0). Any UID, read-only root.

| Variable | Use |
|---|---|
| `SECRET` / `SECRET_FILE` | shared with OpenProject (`OPENPROJECT_COLLABORATIVE__EDITING__HOCUSPOCUS__SECRET`); required |
| `OPENPROJECT_URL` | internal address of OpenProject, e.g. `http://openproject-web:8080` |
| `OPENPROJECT_HTTPS` | `true` when OpenProject runs with HTTPS on |

Browsers connect to it directly, so it needs its own Route (`wss://`), with a long timeout.
