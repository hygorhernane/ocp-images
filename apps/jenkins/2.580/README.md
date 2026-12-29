# jenkins 2.580

Jenkins 2.580.3, automation server for builds and deployments (long-term support line), on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The first start prints a password in the log; the web page asks for it and then installs the plugins. No plugins are in the image.

| Path / port / variable | What |
|---|---|
| `/var/jenkins_home` | Everything Jenkins keeps: needs a volume |
| 8080, 50000 | Web page (`/login`), agents (not needed when the agents use WebSocket) |
| `CASC_JENKINS_CONFIG` | Settings from YAML files, with the plugin *Configuration as Code* |

Run the builds in agents (plugin *Kubernetes*), not in this pod: it has Git but no build tools.
