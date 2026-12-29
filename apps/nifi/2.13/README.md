# nifi 2.13

Apache NiFi 2.13.0, moves data between systems and changes it on the way, drawn as a flow in the browser, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Opens on 8443 with HTTPS and a certificate it makes itself. On a Route use *passthrough* or *reencrypt*.

| Path / port / variable | What |
|---|---|
| `/var/nifi` | Flow, settings, keys and the data in transit: needs a volume |
| `/etc/nifi` | Mounted files replace those in `conf`, for example `authorizers.xml` or `login-identity-providers.xml` |
| 8443 | Web page and API (`/nifi`) |
| `SINGLE_USER_CREDENTIALS_USERNAME`, `SINGLE_USER_CREDENTIALS_PASSWORD` | The login: 4 characters or more, and 12 or more for the password. Without them NiFi makes both and prints them once in the log |
| `nifi.web.proxy.host` | Public host name and port, for example `nifi.example.com:443`: NiFi refuses other names |
| `nifi.sensitive.props.key` | Key for the passwords inside the flow; without it NiFi makes one and keeps it on the volume |
| `nifi.…` | Every variable with such a name goes into `nifi.properties`, for example `nifi.security.user.oidc.discovery.url` for Keycloak |
| `JAVA_HEAP` | Default `-XX:MaxRAMPercentage=60`; give the pod 2 GiB or more |

`/tmp` needs about 2 GiB: NiFi unpacks its parts there at each start. Processors in Python need a Python that is not in the image. Several nodes need ZooKeeper or the Kubernetes state provider; this image was tested with one.
