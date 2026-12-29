# jitsi-web (Jitsi Meet stable-11653)

The Jitsi Meet web client (Jitsi's built files, from its signed package) on our [nginx](../../nginx/1.26), port
8080. Passes XMPP (websocket, BOSH) to [jitsi-prosody](../../jitsi-prosody/11653) and bridge websockets to
[jitsi-jvb](../../jitsi-jvb/11653). Any UID, read-only root.

| Variable | Default |
|---|---|
| `JITSI_XMPP_DOMAIN` | `meet.jitsi` (internal XMPP domain, the same in all four images) |
| `JITSI_PROSODY_HOST`, `JITSI_JVB_HOST` | `jitsi-prosody`, `jitsi-jvb` (service names) |
| `JITSI_DEFAULT_LANGUAGE` | `en` |

For full control mount your own `config.js` at `/etc/jitsi/meet/config.js`.
