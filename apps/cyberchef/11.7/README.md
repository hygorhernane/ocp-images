# cyberchef 11.7

CyberChef 11.7.0, decodes, converts and looks into data, all in the browser, served by our nginx image. The files are the project's own, checked against their checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

For security teams that may not paste data into websites: what people type stays in their own browser. The browser is told to talk to this server only, so the step "HTTP request" doesn't reach other sites.

| Port | What |
|---|---|
| 8080 | Web page; `/healthz` |
