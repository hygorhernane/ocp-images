# element-web 1.12

Element Web (the Matrix chat client), the official release files (SHA-256 checked) served by our
[nginx](../../nginx/1.26) on 8080. One self-contained image.

| Variable | Use |
|---|---|
| `ELEMENT_HOMESERVER_URL` | Matrix server address (required unless you mount a config) |
| `ELEMENT_SERVER_NAME` | Default: the host of the URL |
| `ELEMENT_BRAND` | Default `Element` |

For full control mount your own `config.json` at `/etc/element/config.json`.
