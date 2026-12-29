# postgrest 18.0

PostgREST 18.0, turns a PostgreSQL database into a web API. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The rights of the database decide what each caller may see: give the role for visitors `SELECT` on the published tables only.

| Port / variable | What |
|---|---|
| 3000 | The API; `/` describes it as OpenAPI |
| 3001 | `/live`, `/ready`, `/metrics` |
| `PGRST_DB_URI` | `postgres://user:password@host:5432/db`, from a Secret |
| `PGRST_DB_SCHEMAS` | Schema to publish |
| `PGRST_DB_ANON_ROLE` | Database role for callers without a token |
| `PGRST_JWT_SECRET` | Key or JWKS (for example Keycloak's) that signs the tokens |
