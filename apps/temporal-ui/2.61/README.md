# temporal-ui 2.61

The web page of Temporal 2.61.0, the project's own binary (checked against its checksum) on Red Hat's hardened static image. No shell, no package manager; runs as any UID with a read-only root.

| Port / variable | What |
|---|---|
| 8080 | Web page (`/healthz`) |
| `TEMPORAL_ADDRESS` | The Temporal server: `temporal:7233` |
| `TEMPORAL_DEFAULT_NAMESPACE` | Namespace shown first |
| `TEMPORAL_CORS_ORIGINS` | The page's public address |
| `TEMPORAL_AUTH_ENABLED`, `TEMPORAL_AUTH_PROVIDER_URL`, `TEMPORAL_AUTH_CLIENT_ID`, `TEMPORAL_AUTH_CLIENT_SECRET`, `TEMPORAL_AUTH_CALLBACK_URL` | Login with OIDC; without it the page is open |
