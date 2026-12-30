# jenkins-agent 2.580

Agent for [Jenkins](../../jenkins/2.580) 2.580.3: runs the steps of a build in a pod of its own, on Red Hat's hardened OpenJDK 21. The agent program is taken from the Jenkins release, so the two always fit. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Use it as the container `jnlp` of a pod template; Jenkins' Kubernetes plugin sets the variables. It connects over WebSocket through Jenkins' web port when `JENKINS_WEB_SOCKET=true`.

| Path / variable | What |
|---|---|
| `/home/jenkins/agent` | Work folder of the build: an emptyDir |
| `JENKINS_URL`, `JENKINS_SECRET`, `JENKINS_AGENT_NAME`, `JENKINS_WEB_SOCKET` | Set by Jenkins |
| `JAVA_OPTS` | Options for the agent's Java |
| `/etc/pki/ca-trust/source/anchors` | Certificate authorities of your own (PEM files): trusted by the agent, Git and curl |

It has Git, SSH, curl, jq, tar and unzip. For compilers, add a second container with your build image to the pod template (`container('maven') { ... }`).
