# dependency-track-frontend 5.2

The web page of Dependency-Track 5.2.3 (static files, checked against their checksum) on Red Hat's hardened NGINX. Listens on 8080, `/healthz` for probes.

The page calls the API at its own address. On OpenShift make two Routes with the same host: `/` to this image and `/api` to `dependency-track` (port 8080). For an API on another host, or for OIDC, mount your own `config.json` at `/opt/dependency-track-frontend/static/config.json` (`API_BASE_URL`, `OIDC_ISSUER`, `OIDC_CLIENT_ID`).
