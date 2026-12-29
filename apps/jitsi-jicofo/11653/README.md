# jitsi-jicofo (Jitsi Meet stable-11653)

Jicofo, the Jitsi conference focus (starts each meeting and assigns it to a videobridge), on Red Hat's OpenJDK 21
runtime (UBI 10), from Jitsi's signed package. Health on 8888 (`/about/health`), statistics at `/stats`. Any UID.

| Variable | Default |
|---|---|
| `JITSI_XMPP_DOMAIN` | `meet.jitsi` |
| `JITSI_PROSODY_HOST` | `jitsi-prosody` |
| `JICOFO_AUTH_PASSWORD` (or `_FILE`) | required |
| `JICOFO_MAX_MEMORY`, `JAVA_OPTS_APPEND` | `768m`, - |

Own config: mount `/etc/jitsi/jicofo/jicofo.conf`.
