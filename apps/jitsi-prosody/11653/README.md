# jitsi-prosody (Jitsi Meet stable-11653)

Prosody 13 (XMPP server, from EPEL 10) with Jitsi Meet's Prosody plugins and lua-cjson (built from source), on UBI
10. Port 5222 for Jicofo and the videobridge, 5280 for BOSH and websocket (behind jitsi-web). At each start it
writes the config (from Jitsi's own example), makes self-signed certificates for the internal connections and
registers the `focus` and `jvb` accounts. Anonymous guests; no JWT/token login (needs extra Lua libraries). Any UID.

| Variable | Default |
|---|---|
| `JITSI_XMPP_DOMAIN` | `meet.jitsi` |
| `JICOFO_AUTH_PASSWORD`, `JVB_AUTH_PASSWORD` (or `_FILE`) | required; the same values go to jitsi-jicofo and jitsi-jvb |
| `PROSODY_LOG_LEVEL` | `info` |

Data (`/var/lib/prosody`) can be an `emptyDir`: accounts are re-created at start. Own config: mount
`/etc/prosody/prosody.cfg.lua`.
