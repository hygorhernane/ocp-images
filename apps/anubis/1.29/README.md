# anubis 1.29

Anubis 1.29.1, keeps robots that copy whole websites away from yours. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Stands between the Route and the website. The visitor's browser solves a small sum once; search engines and tools that say who they are pass.

| Port / variable | What |
|---|---|
| 8923 | The website, protected |
| 9090 | `/metrics`, `/healthz` |
| `TARGET` | The website behind it, for example `http://127.0.0.1:8080` in the same pod |
| `ED25519_PRIVATE_KEY_HEX` | 64 hexadecimal characters (`openssl rand -hex 32`): with several replicas all need the same |
| `DIFFICULTY` | How hard the sum is (4) |
| `POLICY_FNAME` | Your own rules, from a ConfigMap |
| `SERVE_ROBOTS_TXT=true` | Also asks AI robots to stay away |
