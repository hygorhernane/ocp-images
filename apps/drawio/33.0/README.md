# drawio 33.0

draw.io 33.0.9, the diagram editor, served by our nginx image. The files are the project's own, checked against their checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

It has no accounts and stores nothing: people open and save files on their own computer. Google Drive, OneDrive, GitHub and the like are switched off, and the browser may only talk to this server.

| Port / variable / path | What |
|---|---|
| 8080 | Web page; `/healthz` |
| `DRAWIO_BASE_URL` | Public address, for example `https://draw.example.com`: needed when Nextcloud, Moodle or a wiki embeds the editor |
| `DRAWIO_FRAME_ANCESTORS` | Sites that may embed it, for example `https://cloud.example.com` (default: none but itself) |
| `/etc/drawio/PreConfig.js` | A mounted file replaces the settings made from the variables |

Export to PDF uses the browser's print dialog; the export server is a separate program and not in this image.
