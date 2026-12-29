# reposilite 3.6

Reposilite 3.6.10, small server for Maven packages of your own Java programs, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Give a first token at the start, then make the others and remove it: `args: ["--port=8080", "--token", "admin:$(ADMIN_TOKEN)"]` with `ADMIN_TOKEN` from a Secret. A token given this way lives until the next restart.

| Path / port / variable | What |
|---|---|
| `/data` | Packages, tokens and settings: needs a volume |
| 8080 | Web page, `/releases`, `/snapshots`, `/private`, `/api` |

It can also keep copies of Maven Central, and store in S3: both in the settings on the page.
