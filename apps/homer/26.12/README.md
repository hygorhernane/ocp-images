# homer 26.12

Homer 26.12.4, start page with links to the services of an organisation, served by our nginx image. The files are the project's own, checked against their checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The page is one file, `config.yml`: mount it from a ConfigMap over `/etc/homer`. Without it an example opens.

| Port / path | What |
|---|---|
| 8080 | Web page; `/healthz` |
| `/etc/homer/config.yml` | Title, colours, links |
| `/etc/homer/` | Other files for the page, such as a logo: `logo: "assets/site/logo.png"` |

Everything in `/etc/homer` can be read by the visitors: no keys in there. The page has no login of its own.
