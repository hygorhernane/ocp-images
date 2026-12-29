# swagger-ui 5.36

Swagger UI 5.36.0, shows the documentation of an API and lets people try it, served by our nginx image. The files are the project's own, checked against their checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Port / path / variable | What |
|---|---|
| 8080 | Web page; `/healthz` |
| `/etc/swagger-ui/` | Descriptions (OpenAPI, YAML or JSON), from a ConfigMap; served under `/specs/` |
| `SPEC_URLS` | What to show: `Name=address`, more than one with commas. Default: `Example=specs/openapi.yaml` |
| `TRY_IT_OUT` | `false`: people only read, no requests |
| `VALIDATOR_URL` | Empty in the image: the description isn't sent to swagger.io |

"Try it out" sends the request from the visitor's browser, so the API has to allow this page's address (CORS).
