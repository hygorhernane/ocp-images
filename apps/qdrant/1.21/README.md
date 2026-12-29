# qdrant 1.21

Qdrant 1.21.0, the vector database, with its web UI. The official release binary and web UI are checked against
their GitHub release digests; the config files come from the release commit, checksums pinned. The root is made
only of Red Hat Hummingbird packages (glibc, libgcc, CA certificates, tzdata), in Red Hat's builder: no shell, no
package manager, runs as any UID with a read-only root. Telemetry is off.

| Path / port | What |
|---|---|
| `/qdrant/storage` | Data (persistent volume) |
| `/qdrant/snapshots` | Snapshots (volume) |
| `/tmp` | Writable; holds the start-up marker `QDRANT_INIT_FILE_PATH` |
| 6333 | REST API and web UI (`/dashboard`) |
| 6334 | gRPC |

Settings use Qdrant's own variables, `QDRANT__<SECTION>__<KEY>`. Always set `QDRANT__SERVICE__API_KEY` (from a
Secret); without it the API is open. Probes: `/readyz`, `/livez`.

On arm64 the image uses upstream's musl build, since Qdrant ships no arm64 glibc build.

Tested locally and on OpenShift under `restricted-v2`: API key enforced, collection, upsert and search through the
Route, data kept across a pod restart, snapshot, web UI, gRPC port.
