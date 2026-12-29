# openbao 2.7

OpenBao 2.7.4, secrets manager (open-source fork of Vault). It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

OpenBao starts sealed. After the first start run `bao operator init`, keep the keys in a safe place, and unseal (or set up auto-unseal).

| Path / port / variable | What |
|---|---|
| `/openbao/data` | Integrated (Raft) storage: needs a volume |
| `/etc/openbao/openbao.hcl` | Configuration: mount your own for TLS or another storage |
| 8200, 8201 | API and web page, cluster traffic |
| `BAO_API_ADDR`, `BAO_CLUSTER_ADDR`, `BAO_RAFT_NODE_ID` | Set per pod when you run several replicas |
