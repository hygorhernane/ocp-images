# mlflow 3.19

MLflow 3.19.0 from PyPI (checked against its checksum) on Red Hat's hardened Python 3.13, with the PostgreSQL, MySQL and S3 clients. No shell; runs as any UID with a read-only root (`/tmp` must be writable).

| Path / port / variable | What |
|---|---|
| `/var/lib/mlflow` | SQLite database and artifacts, unless they are elsewhere |
| 5000 | API and web page (`/health`) |
| `MLFLOW_BACKEND_STORE_URI` | `postgresql://user:password@host/db` for real use |
| `MLFLOW_ARTIFACTS_DESTINATION` | `s3://bucket`, with `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` and `MLFLOW_S3_ENDPOINT_URL` |
| `MLFLOW_SERVER_ALLOWED_HOSTS` | The Route's name: MLflow refuses other names |

There is no login by default: add `--app-name basic-auth` (with `MLFLOW_FLASK_SERVER_SECRET_KEY`) or put `oauth2-proxy` in front.
