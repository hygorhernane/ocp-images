# opensearch-dashboards 3.10

OpenSearch Dashboards 3.10.0, web page for OpenSearch, on Red Hat's hardened Node.js 22. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Settings are arguments after the image name (`--opensearch.hosts=https://opensearch:9200`), or your own file mounted at `/opt/opensearch-dashboards/config/opensearch_dashboards.yml`. Arguments you give replace the defaults (`--server.host=0.0.0.0 --path.data=/tmp`).

| Port / setting | What |
|---|---|
| 5601 | Web page (`/api/status`) |
| `opensearch.hosts`, `opensearch.username`, `opensearch.password`, `opensearch.ssl.certificateAuthorities` | The OpenSearch server; put the password in the mounted file, from a Secret |
| `opensearch_security.cookie.password` | Same value (32 characters or more) in every replica |
