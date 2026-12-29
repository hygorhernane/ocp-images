# xwiki 18.4

XWiki 18.4 LTS on Tomcat 10.1 and Red Hat's OpenJDK 25 runtime (UBI 10), with the PostgreSQL driver. Port 8080.
The web app is read-only: `hibernate.cfg.xml` and `xwiki.cfg` are written at each start into `/tmp/xwiki-conf`
and served over `WEB-INF` by Tomcat. Data (attachments, extensions, Solr index) in `/var/xwiki`. Any UID.

| Variable | Default |
|---|---|
| `XWIKI_DB_HOST` | required |
| `XWIKI_DB_PORT`, `XWIKI_DB_NAME`, `XWIKI_DB_USER` | `5432`, `xwiki`, `xwiki` |
| `XWIKI_DB_PASSWORD`, `XWIKI_DB_PARAMS`, `XWIKI_DB_POOL_MAX` | -, -, `50` |
| `XWIKI_VALIDATION_KEY`, `XWIKI_ENCRYPTION_KEY` | cookie keys; set both |
| `JAVA_MAX_RAM_PERCENTAGE`, `JAVA_OPTS_APPEND` | `70`, - |

Each variable also reads from `<NAME>_FILE`. One replica; several need XWiki clustering. To change other
`xwiki.properties` settings, build a derived image (XWiki only reads that file from inside the web app).
