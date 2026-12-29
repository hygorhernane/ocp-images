# solr 9.11

[Apache Solr](https://solr.apache.org) 9.11.0 (search platform) on Red Hat's OpenJDK 21 runtime (UBI 10). The
official release, SHA-256 pinned (Apache signature and SHA-512 checked when the pin was set). Standalone mode on port
8983. Everything Solr writes (cores, logs) is in `/var/solr`, a volume. Any UID, no capabilities, read-only root.

| Variable | Use |
|---|---|
| `SOLR_CORE` | Create this core at first start if it does not exist |
| `SOLR_CONFIGSET` | Config set to copy for it (default: Solr's `_default`) |
| `SOLR_CORE_SCHEMA` | Use this schema file for the core (replaces the config set's schema) |
| `SOLR_HEAP`, `SOLR_OPTS`, `SOLR_*` | Solr's own settings (`bin/solr`) |

**CKAN:** the [ckan](../../ckan/2.12) image carries CKAN's schema at `/opt/ckan/solr/schema.xml`. Mount the CKAN image
read-only (an image volume in Kubernetes) and set `SOLR_CORE=ckan` and `SOLR_CORE_SCHEMA=<mount>/opt/ckan/solr/schema.xml`.

```sh
podman run -d -p 8983:8983 -v solr:/var/solr -e SOLR_CORE=search quay.io/hygorhernane/solr:9.11
```

Solr 9 listens on all interfaces here (`SOLR_JETTY_HOST=0.0.0.0`); protect it with a network policy, or enable Solr's
own authentication.
