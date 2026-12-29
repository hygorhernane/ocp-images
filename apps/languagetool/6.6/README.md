# languagetool 6.6

LanguageTool 6.6, checks spelling and grammar in 30 languages, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Texts stay on your own server. LibreOffice, Collabora, the browser add-on and others can use it: give them the address with `/v2`.

| Port / argument | What |
|---|---|
| 8010 | API: `/v2/check`, `/v2/languages`, `/v2/healthcheck` |
| `--config /etc/languagetool/server.properties` | Limits: longest text, checks at a time |

Portuguese has its own rules for Brazil (`pt-BR`). Plan 1 to 2 GB of memory. The project publishes no checksum: the SHA-256 pinned here is of the file as we got it from its site.
