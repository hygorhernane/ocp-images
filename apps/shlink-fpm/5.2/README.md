# shlink-fpm 5.2

Shlink 5.2.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

For links and QR codes on posters. This is the server with its REST API; `shlink-web-client` is a separate web page for it. Everything is in the database: no volume. Run `shlink-setup` with the same image as an init container or a Job.

| Variable | What |
|---|---|
| `DB_DRIVER` | `postgres`, `maria` or `mysql`, with `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` |
| `DEFAULT_DOMAIN`, `IS_HTTPS_ENABLED=true` | The short address |
| `INITIAL_API_KEY` | For `shlink-setup`: the first key of the API |
| `GEOLITE_LICENSE_KEY` | Country and city of the visits, with a free MaxMind key |
| `REDIS_SERVERS` | Needed for more than one replica |
| `ANONYMIZE_REMOTE_ADDR` | `true`: only part of the visitor's address is kept |

`/rest/health` answers for the probes. New versions: run `shlink-setup` again.
