# opa 1.23

Open Policy Agent 1.23.3, decides who may do what, from rules written as code. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Reads its rules at the start and answers over HTTP. Keeps nothing on disk.

| Port / variable | What |
|---|---|
| 8181 | API: `/v1/data/...` answers, `/v1/policies` holds the rules, `/health`, `/metrics` |
| `--bundle /policies` | Argument: rules from a mounted folder; `--set` options fetch them from a server |
| `--authentication=token --authorization=basic` | Arguments: without them anyone who reaches the port can change the rules. A NetworkPolicy, or port 8181 on `127.0.0.1` beside the app, does the same |
