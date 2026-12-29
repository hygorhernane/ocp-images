# woodpecker-agent 3.21

Woodpecker agent 3.21.0, runs the builds of Woodpecker as pods. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Each build step becomes a pod. The service account of the agent needs the right to make pods, volume claims, Services and Secrets in the namespace of the builds.

| Path / port / variable | What |
|---|---|
| `/etc/woodpecker` | The agent's own number (an emptyDir is enough) |
| 3000 | `/healthz` |
| `WOODPECKER_SERVER` | `woodpecker-server:9000` |
| `WOODPECKER_AGENT_SECRET` or `_FILE` | The same random string in the server and the agents |
| `WOODPECKER_BACKEND_K8S_NAMESPACE`, `_STORAGE_CLASS`, `_VOLUME_SIZE`, `_STORAGE_RWX` | Where and how the builds run |
