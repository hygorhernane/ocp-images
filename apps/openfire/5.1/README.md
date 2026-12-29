# openfire 5.1

Openfire 5.1.2, chat server for the XMPP protocol, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The first visit to port 9090 sets up the database and the administrator, so do it right after the installation. **Never put port 9090 on a Route for everybody:** it's the administration.

| Path / port / variable | What |
|---|---|
| `/var/lib/openfire` | Settings, keys, plugins and the built-in database: needs a volume. The first start fills an empty one |
| 9090 | Administration |
| 5222, 5269 | Chat programs, other servers: need a LoadBalancer Service, or a passthrough Route with TLS |
| 7070 | Chat in the browser (`/http-bind/`, WebSocket at `/ws/`), when switched on |
| `JAVA_OPTS` | More options for Java |

PostgreSQL, MySQL and LDAP or Active Directory for the accounts are chosen in the setup.
