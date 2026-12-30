# airflow 3.4

Apache Airflow 3.4.1 on Red Hat's hardened Python 3.13 (Red Hat Hardened Images).
- **Source:** PyPI, with Airflow's official constraints file for 3.4.1 and Python 3.13, so every dependency is
  pinned. The file is kept in the image at `/opt/airflow-venv/constraints.txt`.
- **Providers included:** Celery, Kubernetes (`cncf.kubernetes`), PostgreSQL, Redis, StatsD, OpenTelemetry, Git (DAG
  bundles), FAB (sign-in, roles, OpenID Connect), Amazon (logs in S3), SMTP, HTTP.
- **Added packages,** from Red Hat's Hummingbird repository: bash, coreutils and the usual text tools (the
  BashOperator needs them), git, an SSH client and libpq.
- No package manager; runs as any UID with a read-only root. Settings come from `AIRFLOW__SECTION__KEY` variables;
  the shipped `airflow.cfg` is empty.

| Path / port | What |
|---|---|
| `/opt/airflow/dags` | DAGs (a volume, a ConfigMap, git-sync or a Git DAG bundle) |
| `/opt/airflow/logs` | Task logs (a volume shared by the components, or remote logging) |
| `/tmp` | Writable |
| 8080 | API server and web UI |

## Run

The command is the `airflow` subcommand: `db migrate` (as a Job, first), then `api-server`, `scheduler`,
`dag-processor`, `triggerer` and, with the CeleryExecutor, `celery worker`.

Settings every deployment needs:
- `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`, e.g. `postgresql+psycopg2://airflow:...@airflow-db:5432/airflow`
- `AIRFLOW__CORE__FERNET_KEY` and `AIRFLOW__API_AUTH__JWT_SECRET`, from a Secret, the same in every component
- `AIRFLOW__CORE__EXECUTION_API_SERVER_URL=http://<api-service>:8080/execution/`, so tasks reach the API server
- `AIRFLOW__API__BASE_URL=https://<route host>`

The web login comes from the auth manager you choose: `SimpleAuthManager` for tests, the FAB or Keycloak auth
manager for real use.

## Build

```
hack/build.sh apps/airflow/3.4
```

Tested on this machine (PostgreSQL, LocalExecutor; a DAG with a Python and a Bash task; random UID, read-only root)
and on OpenShift (migrate Job, API server, scheduler, DAG processor and triggerer; all healthy; the API refuses calls
without a token; the DAG ran through the Route; `restricted-v2`).
