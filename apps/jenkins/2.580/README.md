# jenkins 2.580

Jenkins 2.580.3, automation server for builds and deployments (long-term support line), on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

114 plugins are in the image, in fixed versions ([plugins.lock](plugins.lock), with checksums): pipelines, Git, GitHub, GitLab and Gitea, builds in Kubernetes pods, settings as code, OpenID Connect, permissions, metrics and traces. Nothing is downloaded at the start, so it also works without internet. [plugins.txt](plugins.txt) has the ones that were chosen; the others are what they need.

The first start prints a password in the log, unless you turn the setup page off (`JAVA_OPTS=-Djenkins.install.runSetupWizard=false`) and give the settings as code.

| Path / port / variable | What |
|---|---|
| `/var/jenkins_home` | Everything Jenkins keeps: needs a volume |
| 8080, 50000 | Web page (`/login`), agents (not needed when the agents use WebSocket) |
| `CASC_JENKINS_CONFIG` | Settings from YAML files (plugin *Configuration as Code*) |
| `JAVA_OPTS` | Options for Java |
| `JENKINS_PLUGINS` | `image` (default): the image's plugins are put in place when they are missing or newer. `none`: Jenkins without them |
| `JENKINS_PLUGINS_OFF` | Names of plugins to switch off, with spaces between |
| `/etc/pki/ca-trust/source/anchors` | Mount certificate authorities of your own here (PEM files): Java and Git trust them |
| `JENKINS_ALLOW_DOWNGRADE` | `true` starts an older Jenkins on newer data; refused otherwise |

Run the builds in agents, not in this container: [jenkins-agent](../../jenkins-agent/2.580) is made for that.
