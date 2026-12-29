# flink 2.4

Apache Flink 2.4.0 (Scala 2.12), on Red Hat's hardened OpenJDK 21 runtime (Red Hat Hardened Images).
- **Source:** the official binary release, SHA-512 pinned. Its ASF GPG signature was checked when the version was
  added (key `E11F 7920 5363 8C56 C98A CFAD B5B6 38DC A5F9 4E4A`).
- **Entrypoint:** Flink's official Docker entrypoint (`apache/flink-docker`, commit and checksum pinned), with two
  small changes: it honours `FLINK_CONF_DIR`, and it loads jemalloc from Red Hat's path. A small wrapper
  (`/docker-entrypoint.sh`) copies the configuration to `/tmp` when the root is read-only, because the entrypoint
  writes the settings it's given into that folder.
- **Added packages,** from Red Hat's Hummingbird repository: bash, coreutils, procps-ng, findutils, grep, sed, gawk,
  hostname, util-linux, envsubst and jemalloc.
- No package manager; runs as any UID with a read-only root. Works with the Flink Kubernetes Operator and with
  native Kubernetes deployments.

| Path / port | What |
|---|---|
| `/opt/flink` | Flink (`FLINK_HOME`); examples in `/opt/flink/examples` |
| `/opt/flink/log`, `/tmp` | Writable: mount `emptyDir` volumes |
| 6123 / 6124 / 6122 | JobManager RPC / blob server / TaskManager RPC |
| 8081 | REST API and web UI |

## Configuration

Settings go in the `FLINK_PROPERTIES` variable, one `key: value` per line, as with the upstream image. On
Kubernetes, the JobManager must listen on all addresses:

```
jobmanager.rpc.address: flink-jobmanager
jobmanager.bind-host: 0.0.0.0
taskmanager.bind-host: 0.0.0.0
rest.bind-address: 0.0.0.0
```

Without the two `bind-host` lines, TaskManagers in other pods can't register.

Commands: `jobmanager`, `taskmanager`, `standalone-job`, `history-server`, or any other command.

## Build

```
hack/build.sh apps/flink/2.4
```

Tested on this machine (JobManager plus TaskManager, WordCount, random UID, read-only root) and on OpenShift (session
cluster with 2 TaskManagers, WordCount at parallelism 2, web UI through an edge Route, `restricted-v2`).
