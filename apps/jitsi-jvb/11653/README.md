# jitsi-jvb (Jitsi Meet stable-11653)

Jitsi Videobridge, which forwards each meeting's audio and video, on Red Hat's OpenJDK 21 runtime (UBI 10), from
Jitsi's signed package. Media on UDP (default 10000), bridge websocket on 9090 (behind jitsi-web), health and
statistics on 8080 (`/about/health`, `/debug/stats`). Any UID.

| Variable | Default |
|---|---|
| `JITSI_XMPP_DOMAIN`, `JITSI_PROSODY_HOST` | `meet.jitsi`, `jitsi-prosody` |
| `JVB_AUTH_PASSWORD` (or `_FILE`) | required |
| `JITSI_PUBLIC_HOST` | public host of the web client (for `wss://<host>/colibri-ws/...`) |
| `JVB_PORT` | `10000` (UDP) |
| `JVB_ADVERTISE_IPS` | public IPs browsers send media to: a LoadBalancer IP, or the node IP with a NodePort |
| `JVB_WS_SERVER_ID`, `JVB_REQUIRE_VALID_ADDRESS`, `VIDEOBRIDGE_MAX_MEMORY` | `jvb`, `false`, `1024m` |

Browsers must reach the UDP port directly. With a NodePort, set `JVB_PORT` to the node port number (the bridge
advertises its own port) and advertise the node IP. Own config: mount `/etc/jitsi/videobridge/jvb.conf`.
