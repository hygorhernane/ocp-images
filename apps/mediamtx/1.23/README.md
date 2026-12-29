# mediamtx 1.23

MediaMTX 1.23.0, live video server: takes one stream and serves it to browsers, players and cameras. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

**The project's own settings let everybody send and watch.** Set users in `authInternalUsers` before you open it to others.

| Path / port / variable | What |
|---|---|
| `/etc/mediamtx/mediamtx.yml` | Settings: mount your own |
| `/recordings` | For recordings, with `MTX_PATHDEFAULTS_RECORD=yes` and `MTX_PATHDEFAULTS_RECORDPATH=/recordings/%path/%Y-%m-%d_%H-%M-%S-%f` |
| 8888, 8889 | In the browser: HLS and WebRTC. A Route can carry them |
| 8554, 1935, 8890/UDP, 8189/UDP | RTSP, RTMP, SRT, WebRTC media: need a LoadBalancer or NodePort Service |
| `MTX_...` | Any setting in capitals, for example `MTX_API=yes` |

Cameras (RTSP) can be a source: `paths: {gate: {source: rtsp://camera/stream}}`.
