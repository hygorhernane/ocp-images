# Changelog

Image tags are `<version>-<revision>`: the app's own version, and our revision for rebuilds of the same version
(base fixes, packaging changes). Every image listed here is tested with a random UID, no capabilities and a read-only
root filesystem, locally with Podman and on OpenShift 5.0 under the default `restricted-v2` policy.

## Current versions

| Image | Version | Rev | Base | What it is |
|---|---|---|---|---|
| php | 8.5.14 | 2 | Red Hat Hardened Images `hi/php` | Base of the PHP family: PHP command line with intl, gd, zip, pgsql, ldap, soap, bcmath, gmp, redis, apcu; no shell |
| php-fpm | 8.5.14 | 3 | php 8.5 | PHP-FPM for PHP apps behind nginx: php plus Red Hat's php-fpm package |
| php | 8.4.29, 8.3.38, 8.2.37, 8.1.34 | 2 | Hummingbird packages (PHP built from Fedora's recipe in Red Hat's builder) | Same as php 8.5, for apps that need an older PHP. 8.2 ends 2026-12-31; 8.1 is end of life |
| php-fpm | 8.4.29, 8.3.38, 8.2.37, 8.1.34 | 2 | php of the same version | PHP-FPM for those versions |
| moodle-fpm | 5.3.2 | 4 | php-fpm 8.4 | Moodle LMS (PHP-FPM; nginx in front) |
| moodle-fpm | 4.5.17 | 2 | php-fpm 8.3 | Moodle 4.5 LTS |
| odoo | 20.0 | 2 | Red Hat Hardened Images `hi/python` 3.13 | Odoo Community (ERP/CRM) with wkhtmltopdf for PDF reports |
| spark | 4.3.0 | 2 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Apache Spark with PySpark; Spark's Kubernetes entrypoint |
| flink | 2.4.0 | 2 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Apache Flink with Flink's official entrypoint |
| airflow | 3.4.1 | 2 | Red Hat Hardened Images `hi/python` 3.13 | Apache Airflow with Celery, Kubernetes, PostgreSQL, Redis, OTel, Git providers |
| superset | 6.1.0 | 2 | Red Hat Hardened Images `hi/python` 3.12 | Apache Superset with the PostgreSQL driver, no shell |
| uptime-kuma | 2.5.13 | 2 | Red Hat Hardened Images `hi/nodejs` 24 | Uptime monitoring and status pages |
| qdrant | 1.21.0 | 2 | Hummingbird packages (new root, no shell) | Vector database with its web UI |
| gitea | 28.5.0 | 2 | Red Hat Hardened Images `hi/git` 2.56.1 | Self-hosted Git service; built-in SSH and LFS servers |
| glpi-fpm | 12.0.3 | 3 | php-fpm 8.5 | GLPI IT service management and inventory |
| limesurvey-fpm | 7.16.0 | 1 | php-fpm 8.5 | LimeSurvey online surveys |
| nextcloud-fpm | 35.0.4 | 2 | php-fpm 8.5 | Nextcloud files and collaboration |
| nextcloud-fpm | 34.0.7 | 4 | php-fpm 8.5 | Nextcloud 34, the step before 35 |
| wordpress-fpm | 7.2 | 2 | php-fpm 8.5 | WordPress, with WP-CLI |
| drupal-fpm | 11.5.1 | 3 | php-fpm 8.5 | Drupal (recommended project), with Drush |
| joomla-fpm | 6.2.2 | 2 | php-fpm 8.5 | Joomla CMS |
| matomo-fpm | 6.0.1 | 3 | php-fpm 8.5 | Matomo web analytics |
| mediawiki-fpm | 1.47.2 | 1 | php-fpm 8.5 | MediaWiki |
| phpmyadmin-fpm | 5.2.3 | 2 | php-fpm 8.5 | phpMyAdmin (stateless) |
| snipeit-fpm | 8.8.7 | 3 | php-fpm 8.5 | Snipe-IT IT asset management |
| roundcube-fpm | 1.7.7 | 2 | php-fpm 8.5 | Roundcube webmail |
| nginx | 1.26 | 3 | UBI 10 minimal | Web front for the PHP apps and static sites |
| valkey | 9.2.2 | 2 | UBI 10 minimal | Key-value store (Redis-compatible) |
| memcached | 1.6 | 2 | UBI 10 minimal | Memory cache |
| haproxy | 3.0 | 2 | UBI 10 minimal | Load balancer and proxy |
| traefik | 3.8.3 | 2 | UBI 10 minimal | Reverse proxy |
| nats | 2.15.4 | 2 | UBI 10 minimal | Messaging |
| seaweedfs | 4.59 | 3 | UBI 10 minimal | S3-compatible object storage |
| kube-tools | 1.37 | 2 | UBI 10 minimal | kubectl, oc, helm, yq, jq for jobs |
| keycloak | 26.8.4 | 2 | UBI 10 OpenJDK 21 | Identity and single sign-on |
| solr | 9.11.0 | 2 | UBI 10 OpenJDK 21 | Search server |
| ckan | 2.12.2 | 3 | UBI 10 minimal (Python 3.12) | Open data portal |
| xwiki | 18.4.10 | 2 | UBI 10 OpenJDK 25 | Wiki |
| cryptpad | 2026.10.2 | 2 | UBI 10 Node.js 22 | End-to-end encrypted office suite |
| collabora | 26.04.7.1 | 2 | UBI 10 | Collabora Online (CODE) document editing |
| openproject | 18.0.3 | 2 | UBI 10 (Ruby) | Project management |
| openproject-hocuspocus | 18.0.3 | 2 | UBI 10 Node.js 24 | OpenProject real-time editing server |
| synapse | 1.167.1 | 2 | UBI 10 minimal (Python) | Matrix chat server |
| element-web | 1.12.38 | 2 | nginx | Matrix web client |
| jitsi-web, jitsi-prosody, jitsi-jicofo, jitsi-jvb | 11653 | 2 | UBI 10 (OpenJDK 21 for Java parts) | Jitsi Meet video conferencing |
| livekit | 1.14.1 | 2 | UBI 10 minimal | WebRTC media server |
| postfix | 3.11.8 | 2 | UBI 10 | Mail relay |
| clamav | 1.4 | 2 | UBI 10 minimal | Antivirus daemon and signature updates |
| clamav-icap | 0.6 | 2 | UBI 10 minimal | ICAP virus scanning, fails closed when ClamAV is down |
| gotenberg | 9.18.0 | 1 | UBI 10 minimal | Document to PDF API (Chromium and LibreOffice) |
| gotenberg-chromium | 9.18.0 | 1 | UBI 10 minimal | HTML to PDF API (Chromium only) |
| adminer-fpm | 6.3.4 | 1 | php-fpm 8.5 | Adminer, database administration in one page: PostgreSQL, MySQL, SQLite |
| artemis | 2.58.0 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apache Artemis, message broker: AMQP, MQTT, STOMP, JMS |
| atlantis | 0.50.0 | 1 | Red Hat Hardened Images `hi/git` | Atlantis, OpenTofu and Terraform plans in pull requests |
| bookstack-fpm | 26.12.1 | 1 | php-fpm 8.5 | BookStack, wiki for documentation |
| cassandra | 5.0.9 | 1 | UBI 9 OpenJDK 17 | Apache Cassandra |
| clickhouse | 26.3.87.14 | 1 | Red Hat Hardened Images `hi/core-runtime` 2.43 | ClickHouse, column database for analytics (26.3 LTS) |
| dependency-track-frontend | 5.2.3 | 1 | Red Hat Hardened Images `hi/nginx` 1.30 | Dependency-Track web page |
| dependency-track | 5.2.3 | 1 | Red Hat Hardened Images `hi/openjdk` 25 | Dependency-Track, follows the vulnerabilities of your software from its SBOMs (API server) |
| dokuwiki-fpm | 2026-07-14d | 1 | php-fpm 8.5 | DokuWiki, wiki that keeps its pages in text files |
| dolt | 2.9.1 | 1 | Red Hat Hardened Images `hi/static` | Dolt, MySQL-compatible database with Git-style versions |
| firefly-iii-fpm | 6.7.25 | 1 | php-fpm 8.5 | Firefly III, personal finance manager |
| forgejo | 17.0.5 | 1 | Red Hat Hardened Images `hi/git` | Forgejo, self-hosted Git service |
| freshrss-fpm | 1.31.1 | 1 | php-fpm 8.5 | FreshRSS, RSS and Atom reader |
| ghost | 6.85.2 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | Ghost, blog and newsletters |
| gotify | 3.2.0 | 1 | Red Hat Hardened Images `hi/core-runtime` 2.43 | Gotify, push notification server with apps and a web page |
| kafka-ui | 1.5.1 | 1 | Red Hat Hardened Images `hi/openjdk` 25 | Kafbat UI, web page for Apache Kafka clusters |
| kanboard-fpm | 1.2.60 | 1 | php-fpm 8.5 | Kanboard, Kanban project management |
| mailpit | 1.35.1 | 1 | Red Hat Hardened Images `hi/static` | Mailpit, test mail server: catches mail and shows it in a web page |
| meilisearch | 1.60.2 | 1 | Red Hat Hardened Images `hi/core-runtime` 2.43 | Meilisearch, search engine for apps and sites (community edition) |
| memos | 26.11.3 | 1 | Red Hat Hardened Images `hi/static` | Memos, quick notes, self-hosted |
| metabase | 0.66.3 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Metabase, dashboards and questions over your databases |
| miniflux | 2.3.7 | 1 | Red Hat Hardened Images `hi/static` | Miniflux, minimalist feed reader |
| mlflow | 3.19.0 | 1 | Red Hat Hardened Images `hi/python` 3.13 | MLflow, experiments, models and traces for machine learning and AI |
| mysqld-exporter | 0.21.0 | 1 | Red Hat Hardened Images `hi/static` | mysqld_exporter, Prometheus metrics of MySQL and MariaDB |
| nessie | 0.110.2 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Nessie, Iceberg catalog with Git-like branches |
| netbox | 4.7.8 | 1 | Red Hat Hardened Images `hi/python` 3.13 | NetBox, inventory of networks, addresses and racks |
| nginx-exporter | 1.5.5 | 1 | Red Hat Hardened Images `hi/static` | NGINX Prometheus Exporter, Prometheus metrics of NGINX |
| node-red | 5.0.12 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | Node-RED, flows that connect devices, APIs and services |
| ntfy | 2.40.0 | 1 | Red Hat Hardened Images `hi/static` | ntfy, push notifications to phones and desktops over HTTP |
| openbao | 2.7.4 | 1 | Red Hat Hardened Images `hi/static` | OpenBao, secrets manager (open-source fork of Vault) |
| openfga | 1.23.1 | 1 | Red Hat Hardened Images `hi/static` | OpenFGA, fine-grained authorization server (Zanzibar model) |
| opensearch-dashboards | 3.10.0 | 1 | Red Hat Hardened Images `hi/nodejs` 22 | OpenSearch Dashboards, web page for OpenSearch |
| opensearch | 3.10.1 | 1 | Red Hat Hardened Images `hi/openjdk` 25 | OpenSearch, search and analytics engine, with its security, k-NN and SQL plugins |
| pgadmin4 | 9.20 | 1 | Red Hat Hardened Images `hi/python` 3.13 | pgAdmin, web administration for PostgreSQL |
| php-sodium | 8.4 | 2 | ubi10/ubi:latest | PHP-FPM ${PHP_VERSION} with sodium |
| plone | 6.2.4 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Plone, content management: the backend, with RelStorage for PostgreSQL |
| plone-frontend | 19.9.0 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | Volto, the website of Plone 6 |
| apicurio-registry | 3.4.1 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apicurio Registry, OpenAPI, AsyncAPI and Avro schemas with their versions |
| authelia | 4.39.28 | 1 | Red Hat Hardened Images `hi/core-runtime` | Authelia, sign-in portal with second factor and OpenID Connect |
| dolibarr-fpm | 24.0.4 | 1 | php-fpm 8.5 | Dolibarr, ERP and CRM |
| drawio | 33.0.9 | 1 | nginx | draw.io, diagram editor |
| elasticsearch-exporter | 1.11.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Prometheus metrics of Elasticsearch and OpenSearch |
| espocrm-fpm | 10.1.10 | 1 | php-fpm 8.5 | EspoCRM, customer relations |
| gatus | 5.38.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Gatus, status page that checks services and sends alerts |
| geoserver | 3.0.3 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | GeoServer, maps and geographic data: WMS, WFS, WCS, WMTS |
| headscale | 0.29.9 | 1 | Red Hat Hardened Images `hi/static` (empty) | Headscale, coordination server for Tailscale clients |
| healthchecks | 5.1 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Healthchecks, tells you when a planned job did not run |
| hedgedoc | 1.12.3 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | HedgeDoc, Markdown notes written together |
| humhub-fpm | 1.19.6 | 1 | php-fpm 8.5 | HumHub, internal social network |
| influxdb | 2.10.3 | 1 | Red Hat Hardened Images `hi/static` (empty) | InfluxDB 2, time series database |
| jenkins | 2.580.3 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Jenkins, builds and deployments (long-term support line) |
| kafka-exporter | 1.12.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Prometheus metrics of Kafka topics and consumer groups |
| kimai-fpm | 2.78.0 | 1 | php-fpm 8.5 | Kimai, time tracking |
| kroki | 0.39.0 | 1 | UBI 10 minimal | Kroki, diagrams from text: PlantUML, C4, GraphViz, D2, Structurizr |
| leantime-fpm | 3.19.1 | 1 | php-fpm 8.5 | Leantime, project management |
| listmonk | 6.2.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | listmonk, newsletters and mailing lists |
| lldap | 0.6.4 | 1 | Red Hat Hardened Images `hi/static` (empty) | LLDAP, small LDAP directory with a web page |
| mantisbt-fpm | 2.29.0 | 1 | php-fpm 8.5 | MantisBT, bug tracker |
| martin | 2.1.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Martin, map tile server for PostGIS |
| mattermost | 11.7.18 | 1 | Red Hat Hardened Images `hi/core-runtime` | Mattermost Team Edition, team chat (extended support line) |
| nifi | 2.13.0 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apache NiFi, moves and changes data between systems |
| ojs-fpm | 3.5.0.7 | 1 | php-fpm 8.5 | Open Journal Systems, scientific journals |
| omeka-s-fpm | 4.3.0 | 1 | php-fpm 8.5 | Omeka S, digital collections of museums, archives and libraries |
| openrefine | 3.10.1 | 2 | Red Hat Hardened Images `hi/openjdk` 21 | OpenRefine, cleans and converts tables |
| osticket-fpm | 1.18.5 | 1 | php-fpm 8.4 | osTicket, help desk |
| pygeoapi | 0.25.0 | 1 | Red Hat Hardened Images `hi/python` 3.13 | pygeoapi, geographic data with the OGC API standards |
| snmp-exporter | 0.31.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Prometheus metrics of switches, printers and UPS over SNMP |
| tika | 4.3.0 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apache Tika, text and metadata out of documents |
| typo3-fpm | 14.3.14 | 1 | php-fpm 8.5 | TYPO3 CMS |
| vaultwarden | 1.38.0 | 1 | Red Hat Hardened Images `hi/core-runtime` | Vaultwarden, password manager for teams (built from source) |
| vikunja | 2.9.1 | 1 | Red Hat Hardened Images `hi/static` (empty) | Vikunja, tasks and projects: lists, boards, Gantt charts |
| wiki-js | 3.13.0 | 1 | Red Hat Hardened Images `hi/nodejs` 26 | Wiki.js, wiki |
| woodpecker-agent | 3.21.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Woodpecker CI: runs the builds as pods |
| woodpecker-server | 3.21.0 | 1 | Red Hat Hardened Images `hi/static` (empty) | Woodpecker CI for Forgejo, Gitea, GitHub and GitLab: the server |
| polaris | 1.10.0 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apache Polaris, Iceberg REST catalog for Spark, Flink, Trino |
| postgres-exporter | 0.21.1 | 1 | Red Hat Hardened Images `hi/static` | postgres_exporter, Prometheus metrics of PostgreSQL |
| privatebin-fpm | 2.1.1 | 1 | php-fpm 8.5 | PrivateBin, encrypted pastebin: the server never sees the text |
| pushgateway | 1.11.4 | 1 | Red Hat Hardened Images `hi/static` | Pushgateway, receives metrics from short jobs for Prometheus |
| questdb | 10.4.0 | 1 | Red Hat Hardened Images `hi/openjdk` 25 | QuestDB, time series database with SQL |
| redis-exporter | 1.100.0 | 1 | Red Hat Hardened Images `hi/static` | redis_exporter, Prometheus metrics of Valkey and Redis |
| rest-server | 0.15.0 | 1 | Red Hat Hardened Images `hi/static` | restic REST server, backup target for restic |
| semaphore | 2.20.26 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Semaphore UI, web page that runs Ansible, OpenTofu and scripts |
| statsd-exporter | 0.31.0 | 1 | Red Hat Hardened Images `hi/static` | statsd_exporter, turns StatsD metrics into Prometheus metrics |
| step-ca | 0.31.0 | 1 | Red Hat Hardened Images `hi/static` | step-ca, private certificate authority with ACME (Smallstep) |
| temporal-ui | 2.61.0 | 1 | Red Hat Hardened Images `hi/static` | Temporal UI, web page for Temporal |
| temporal | 1.33.0 | 1 | Red Hat Hardened Images `hi/static` | Temporal, durable workflow engine |
| trino | 484 | 1 | Red Hat Hardened Images `hi/openjdk` 25 | Trino, SQL over data lakes and many databases |
| trivy | 0.77.0 | 1 | Red Hat Hardened Images `hi/static` | Trivy, vulnerability scanner, as a server or a command |
| versitygw | 1.12.0 | 1 | Red Hat Hardened Images `hi/static` | Versity S3 Gateway, S3 access to a folder or file system |
| victorialogs | 1.57.0 | 1 | Red Hat Hardened Images `hi/static` | VictoriaLogs, log database with LogsQL (single node) |
| victoriametrics | 1.159.0 | 1 | Red Hat Hardened Images `hi/static` | VictoriaMetrics, time series database, Prometheus-compatible (single node) |
| wiremock | 3.13.3 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | WireMock, mock server for HTTP APIs |
| zipkin | 3.6.1 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Zipkin, distributed tracing server |
| zitadel | 4.23.2 | 1 | Red Hat Hardened Images `hi/static` | ZITADEL, identity platform: single sign-on, OIDC, SAML, passkeys |
| zookeeper | 3.9.7 | 1 | Red Hat Hardened Images `hi/openjdk` 21 | Apache ZooKeeper, coordination service for distributed apps |
| zot | 2.1.24 | 1 | Red Hat Hardened Images `hi/core-runtime` 2.43 | zot, OCI container registry with web page |
| postgrest | 18.0 | 1 | Red Hat Hardened Images `hi/static` | PostgREST, turns a PostgreSQL database into a web API |
| krakend | 3.0.8 | 1 | Red Hat Hardened Images `hi/core-runtime` | KrakenD, API gateway: one address in front of many services |
| answer | 2.0.4 | 1 | Red Hat Hardened Images `hi/static` | Apache Answer, questions and answers for a community or a help desk |
| opencloud | 9.3.0 | 1 | Red Hat Hardened Images `hi/static` | OpenCloud, file storage and sharing without a database |
| rustdesk-server | 1.1.16 | 1 | Red Hat Hardened Images `hi/static` | RustDesk Server, own server for remote support with RustDesk |
| pgweb | 0.17.0 | 1 | Red Hat Hardened Images `hi/static` | pgweb, small web page to look into PostgreSQL |
| syncthing | 2.2.0 | 1 | Red Hat Hardened Images `hi/static` | Syncthing, keeps folders the same on several computers |
| mediamtx | 1.23.0 | 1 | Red Hat Hardened Images `hi/static` | MediaMTX, live video server: takes one stream and serves it to browsers, players and cameras |
| opa | 1.23.3 | 1 | Red Hat Hardened Images `hi/static` | Open Policy Agent, decides who may do what, from rules written as code |
| cerbos | 0.58.0 | 1 | Red Hat Hardened Images `hi/static` | Cerbos, decides who may do what, for apps with many roles |
| spicedb | 1.58.0 | 1 | Red Hat Hardened Images `hi/static` | SpiceDB, database of permissions: who may do what with which object |
| hydra | 26.2.0 | 1 | Red Hat Hardened Images `hi/static` | Ory Hydra, OAuth 2 and OpenID Connect server for apps that have their own accounts |
| kratos | 26.2.0 | 1 | Red Hat Hardened Images `hi/static` | Ory Kratos, accounts and sign-in for your own apps |
| pocket-id | 3.5.0 | 1 | Red Hat Hardened Images `hi/static` | Pocket ID, sign-in for all your apps with passkeys instead of passwords |
| telegraf | 1.41.0 | 1 | Red Hat Hardened Images `hi/static` | Telegraf, collects measurements from hundreds of kinds of sources |
| vector | 0.64.0 | 1 | Red Hat Hardened Images `hi/static` | Vector, collects, changes and forwards logs and metrics |
| pyroscope | 2.5.1 | 1 | Red Hat Hardened Images `hi/static` | Pyroscope, shows which part of a program uses the processor and the memory |
| quickwit | 0.9.3 | 1 | Red Hat Hardened Images `hi/core-runtime` | Quickwit, search in logs and traces that are kept in S3 |
| rqlite | 10.11.1 | 1 | Red Hat Hardened Images `hi/core-runtime` | rqlite, small database: SQLite with copies on several servers |
| dgraph | 25.5.2 | 1 | Red Hat Hardened Images `hi/core-runtime` | Dgraph, graph database with GraphQL |
| apache-exporter | 1.1.3 | 1 | Red Hat Hardened Images `hi/static` | Apache exporter, Prometheus metrics of the Apache web server |
| memcached-exporter | 0.18.0 | 1 | Red Hat Hardened Images `hi/static` | Memcached exporter, Prometheus metrics of Memcached |
| blackbox-exporter | 0.30.0 | 1 | Red Hat Hardened Images `hi/static` | Blackbox exporter, checks websites, certificates and ports from the outside |
| mongodb-exporter | 0.56.0 | 1 | Red Hat Hardened Images `hi/static` | MongoDB exporter, Prometheus metrics of MongoDB |
| beszel | 0.22.0 | 1 | Red Hat Hardened Images `hi/static` | Beszel, small monitoring page for servers and containers |
| speedtest | 1.1.7 | 1 | Red Hat Hardened Images `hi/static` | LibreSpeed, measures the speed of the internet connection |
| anubis | 1.29.1 | 1 | Red Hat Hardened Images `hi/static` | Anubis, keeps robots that copy whole websites away from yours |
| kiwix | 4.0.0 | 1 | Red Hat Hardened Images `hi/static` | Kiwix, serves Wikipedia, books and courses without internet |
| operaton | 2.2.3 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Operaton, runs business processes drawn as diagrams (BPMN), with task lists and forms |
| traccar | 6.18.1 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Traccar, shows where vehicles are, from more than 200 kinds of GPS trackers |
| openfire | 5.1.2 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Openfire, chat server for the XMPP protocol |
| reposilite | 3.6.10 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Reposilite, small server for Maven packages of your own Java programs |
| fuseki | 6.4.0 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | Apache Jena Fuseki, database and SPARQL server for linked open data |
| opentripplanner | 2.10.0 | 1 | Red Hat Hardened Images `hi/openjdk` 25 runtime | OpenTripPlanner, plans trips by bus, train, bicycle and on foot |
| graphhopper | 11.2 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | GraphHopper, finds the way by car, bicycle or on foot, from OpenStreetMap |
| languagetool | 6.6 | 1 | Red Hat Hardened Images `hi/openjdk` 21 runtime | LanguageTool, checks spelling and grammar in 30 languages |
| kestra | 2.1.3 | 1 | Red Hat Hardened Images `hi/openjdk` 25 runtime | Kestra, runs and watches planned jobs and data flows, written as YAML |
| easyappointments-fpm | 1.6.1 | 1 | php-fpm 8.5 | Easy!Appointments, people book their own appointments on a web page |
| phpipam-fpm | 1.9.5 | 1 | php-fpm 8.5 | phpIPAM, keeps track of IP addresses, networks and VLANs |
| projectsend-fpm | 2.10.0 | 1 | php-fpm 8.5 | ProjectSend, sends files to people outside, each with an own login |
| shlink-fpm | 5.2.1 | 1 | php-fpm 8.5 | Shlink, short links of your own, with numbers about the visits |
| self-service-password-fpm | 1.8.2 | 1 | php-fpm 8.5 | Self Service Password, people change or reset their own LDAP or Active Directory password |
| piwigo-fpm | 16.5.0 | 1 | php-fpm 8.5 | Piwigo, photo archive for an organisation |
| snappymail-fpm | 3.3.3 | 1 | php-fpm 8.5 | SnappyMail, light web page for reading e-mail |
| baikal-fpm | 0.13.1 | 1 | php-fpm 8.5 | Baïkal, calendars and address books for phones and computers (CalDAV, CardDAV) |
| grav-fpm | 2.2.48 | 1 | php-fpm 8.5 | Grav, website without a database, with its administration |
| invoiceplane-fpm | 1.7.2 | 1 | php-fpm 8.5 | InvoicePlane, invoices, quotes and payments for a small organisation |
| backdrop-fpm | 1.35.2 | 1 | php-fpm 8.5 | Backdrop CMS, website for a small organisation, in the style of Drupal 7 |
| cyberchef | 11.7.0 | 1 | nginx 1.26 | CyberChef, decodes, converts and looks into data, all in the browser |
| homer | 26.12.4 | 1 | nginx 1.26 | Homer, start page with links to the services of an organisation |
| swagger-ui | 5.36.0 | 1 | nginx 1.26 | Swagger UI, shows the documentation of an API and lets people try it |
| datasette | 0.65.7 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Datasette, publishes tables as web pages and as an API |
| radicale | 3.9.4 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Radicale, small server for calendars and address books (CalDAV, CardDAV) |
| mapproxy | 8.1.1 | 1 | Red Hat Hardened Images `hi/python` 3.13 | MapProxy, keeps copies of map pictures and makes slow map servers fast |
| pycsw | 2.6.3 | 1 | Red Hat Hardened Images `hi/python` 3.13 | pycsw, catalogue of geographic data (CSW, OpenSearch, OAI-PMH) |
| locust | 2.49.0 | 1 | Red Hat Hardened Images `hi/python` 3.13 | Locust, tests how many people a website can take, with scripts in Python |
| verdaccio | 7.2.1 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | Verdaccio, private store for JavaScript packages, with copies of the public ones |
| renovate | 45.58.1 | 1 | Red Hat Hardened Images `hi/nodejs` 24 | Renovate, opens merge requests when software has new versions |

## 2026-12-29

- **58 more images**, so the catalog has 204 (214 with the version lines), all under open-source licences:
  - for citizens and staff: `easyappointments-fpm`, `answer`, `projectsend-fpm`, `piwigo-fpm`, `backdrop-fpm`, `grav-fpm`, `homer`, `kiwix`, `invoiceplane-fpm`, `shlink-fpm`, `languagetool`
  - maps, transport and open data: `opentripplanner`, `graphhopper`, `traccar`, `mapproxy`, `pycsw`, `datasette`, `fuseki`
  - files, calendars, mail, chat and video: `opencloud`, `syncthing`, `baikal-fpm`, `radicale`, `snappymail-fpm`, `openfire`, `mediamtx`
  - sign-in and permissions: `pocket-id`, `hydra`, `kratos`, `opa`, `cerbos`, `spicedb`, `self-service-password-fpm`; security: `anubis`, `cyberchef`
  - IT departments: `phpipam-fpm`, `rustdesk-server`, `speedtest`, `beszel`
  - processes and jobs: `operaton`, `kestra`; APIs: `krakend`, `postgrest`, `swagger-ui`
  - development: `reposilite`, `verdaccio`, `renovate`, `locust`; data: `rqlite`, `dgraph`, `quickwit`, `pgweb`
  - monitoring: `telegraf`, `vector`, `pyroscope`, and the exporters for Apache, Memcached, MongoDB and for websites from the outside (`blackbox-exporter`)
- Setup commands for `easyappointments-fpm`, `phpipam-fpm`, `projectsend-fpm`, `shlink-fpm`, `piwigo-fpm`, `snappymail-fpm`, `baikal-fpm`, `invoiceplane-fpm`, `backdrop-fpm` and `pycsw`: the program folder is read-only, and nobody can install over a site from the web.
- `phpipam-fpm` carries PEAR's core, which phpIPAM needs, and the packages from its composer.lock. It can't look for hosts with ping: OpenShift doesn't give containers that right.
- `pycsw` 2.6.3 comes from the source on GitHub (it isn't on PyPI and still calls itself 2.6.2), with two old imports taken out so that it runs on Python 3.13. Its setting `allow_internal_requests` stays empty: pycsw reads any text there, also `false`, as yes.
- `piwigo-fpm` and `self-service-password-fpm`: their projects publish no checksum; the SHA-256 pinned here is of the file on their site.
- Not in the catalog: AdGuard Home (its first setup insists on root), iTop (its setup writes its own program code).
- `hack/smoke-test.py` puts saved values into the expected answer too; `hack/smoke-test-ocp.py` gives volumes to preparation steps with another image and takes our own helper images from the cluster.
- **37 more images**, mostly for public bodies, so the catalog has 146 (156 with the version lines). All of them are open source under a free licence:
  - web apps in PHP: `osticket-fpm`, `kimai-fpm`, `typo3-fpm`, `leantime-fpm`, `omeka-s-fpm`, `espocrm-fpm`, `mantisbt-fpm`, `dolibarr-fpm`, `humhub-fpm`, `ojs-fpm`
  - teamwork: `mattermost`, `wiki-js`, `hedgedoc`, `vikunja`, `listmonk`, `drawio`, `kroki`
  - maps and open data: `geoserver`, `pygeoapi`, `martin`, `openrefine`, `tika`, `nifi`
  - identity and security: `authelia`, `lldap`, `vaultwarden`, `headscale`
  - development and monitoring: `jenkins`, `woodpecker-server`, `woodpecker-agent`, `apicurio-registry`, `influxdb`, `gatus`, `healthchecks`, and the exporters for SNMP, Elasticsearch and Kafka
- `kroki` draws PlantUML, C4, GraphViz, D2 and Structurizr; the languages that need other programs are left out. `mattermost` is the Team Edition from the extended support line. `vaultwarden` and `gatus` are built from source.
- `dolibarr-fpm` and `espocrm-fpm` have a one-off setup command, because their web installers want to write into the program folder; that folder is read-only here, and the installers are closed to visitors. `ojs-fpm` is installed with OJS's own command (`php tools/install.php`).
- `openrefine` 3.10.1-2: answers on nodes with many processors too; before, it started and never answered there.
- Dex is not in the catalog: Red Hat's Hardened Images already have it.
- `hack/smoke-test.py` and `hack/smoke-test-ocp.py`: a step may have its own `timeout`, for installers that take minutes.
- **56 new images**, so the catalog has 107. Upstream's own release files with pinned checksums, on Red Hat Hardened Images wherever one fits:
  - security and identity: `openbao`, `openfga`, `step-ca`, `zitadel`, `trivy`, `dependency-track` and its `-frontend`
  - observability: `victoriametrics`, `victorialogs`, `zipkin`, `pushgateway`, and the exporters for PostgreSQL, MySQL, Redis, StatsD and NGINX
  - databases and search: `clickhouse`, `cassandra`, `dolt`, `questdb`, `meilisearch`, `opensearch`, `opensearch-dashboards`, `pgadmin4`, `adminer-fpm`
  - data, AI and messaging: `trino`, `polaris`, `nessie`, `metabase`, `mlflow`, `artemis`, `zookeeper`, `kafka-ui`
  - development and automation: `forgejo`, `atlantis`, `semaphore`, `temporal`, `temporal-ui`, `wiremock`, `node-red`, `zot`
  - storage and small services: `versitygw`, `rest-server`, `ntfy`, `gotify`, `mailpit`, `miniflux`, `memos`
  - web apps: `ghost`, `netbox`, `bookstack-fpm`, `firefly-iii-fpm`, `kanboard-fpm`, `privatebin-fpm`, `freshrss-fpm`, `dokuwiki-fpm`
- `cassandra` is on UBI 9 OpenJDK 17, because Cassandra 5.0 supports only Java 11 and 17. `atlantis` and `semaphore` carry OpenTofu; Terraform is left out for its licence.
- `opensearch` and `opensearch-dashboards` are amd64 only for now.
- `jitsi-*` revision 2: rebuilt from scratch now that Jitsi's download site is back. `jitsi-prosody` ignored a config mounted at `/etc/prosody/prosody.cfg.lua`, because the folder was closed to OpenShift's random users; fixed.
- **Plone:** `plone` 6.2.4 (backend) and `plone-frontend` 19.9.0 (Volto, built from source), so the catalog has 109. `plone` has RelStorage for PostgreSQL, `pdftotext` for the search in PDF files, and commands that make, update and pack a site. Both pass on OpenShift 5.0.
- New tool `hack/smoke-test.py`: starts an image in its own pod the way OpenShift does and really uses it (sign in, store something, restart, read it back). PHP apps run behind the `nginx` image with their own site file. The steps are in `hack/smoke.yaml`.
- New tool `hack/smoke-test-ocp.py`: the same tests on an OpenShift cluster, in real pods under `restricted-v2` with real volumes. All 56 new images pass on OpenShift 5.0.
- Revision 3 of four images, for faults their Helm charts brought to light:
  - `ckan`: uWSGI shared one database connection between its processes, which gave random errors under load; every process now opens its own (`--lazy-apps`).
  - `drupal-fpm`: Drush started its second process through a shell, so database updates, module installs and translations failed; the build now patches that. `drupal-install` downloads the translations of `DRUPAL_LANGCODE`.
  - `snipeit-fpm`: `snipeit-install` also makes the client that personal API tokens need.
  - `matomo-fpm`: PHP's shell functions are off, so that `core:update` and the system check stop trying a shell that is not there.

## 2026-12-28

- **Full rebuild:** every image was built again without the layer cache on today's bases and packages, so each revision goes up by one. The four Jitsi
  images are the exception: Jitsi's download site was down.
- New upstream versions: `limesurvey-fpm` 7.16.0 (fixes a privilege escalation of high severity, LimeSurvey issue 21001), `mediawiki-fpm` 1.47.2,
  `gotenberg` and `gotenberg-chromium` 9.18.0 (LibreOffice 26.8.4, lok 0.0.25). `odoo` 20.0 has the branch of 2026-12-28.
- Parts inside the images: PHP redis extension 6.4.0 in every `php`, oc 5.0.7 in `kube-tools`, Node.js 24.24.0 in the `openproject` build.
- New tools: `hack/build-all.py` rebuilds everything in dependency order, several at a time (`NO_CACHE=1` for a full rebuild), and
  `hack/check-all.py` runs each image like OpenShift does and compares the version it reports with `image.yaml`.

## 2026-12-27

- nextcloud-fpm: new version 35.0.4 (revision 1), and 34.0.7 revision 3. Both read more settings from the PHP file named in
  `NEXTCLOUD_EXTRA_CONFIG`, and the start-up script replaces `container.config.php` only when it changed, in one step, so
  several pods can start on one volume.

## 2026-12-22

- **More PHP versions:** `php` and `php-fpm` 8.4.29, 8.3.38, 8.2.37 and 8.1.34, to cover every Moodle back to 4.5 LTS.
  Red Hat Hardened Images only publish PHP 8.5, so the PHP packages are built in Red Hat's Hummingbird builder from
  Fedora's recipe for each version (`apps/php/<version>/rpm/`, `hack/build-rpms.sh`), against the public Hummingbird
  repository; the images are then made from an empty root, the way Red Hat makes Hardened Images. Extensions whose
  build libraries are not public are left out (ODBC, SNMP, Enchant, pspell, tidy, FreeTDS, Firebird, extra DBA
  back ends; `hack/patch-php-spec.py`), and gd is PHP's bundled copy. No shell, no package manager.
- **moodle-fpm 5.3.2 (revision 3)** moved from PHP 8.5 to 8.4: Moodle's policy lists 8.5 as development only for 5.3.
  Composer now runs on the same PHP packages as the final image.
- **New Apache images:** `spark` 4.3.0 and `flink` 2.4.0 on Red Hat's hardened OpenJDK 21 runtime (official
  release tarballs, SHA-512 pinned, ASF signatures checked; each project's own entrypoint); `airflow` 3.4.1 on hardened
  Python 3.13 (Airflow's constraints file, common providers); `superset` 6.1.0 on hardened Python 3.12 (Superset's
  lock file as constraints, settings from environment variables, no shell). All four run as any UID with a
  read-only root and no package manager.
- **New `odoo` 20.0** Community on Red Hat's hardened Python 3.13: source at a pinned commit, Odoo's pinned
  packages in a virtualenv, wkhtmltopdf 0.12.6.1 (RHEL 9 build), no shell.
- **New `uptime-kuma` 2.5.13** on Red Hat's hardened Node.js 24: tag commit pinned, `npm ci` from the lock file,
  release front end digest pinned; no embedded MariaDB, Chromium or Apprise.
- **New `qdrant` 1.21.0:** official binary and web UI on a root of Red Hat Hummingbird packages, no shell.
- **New `gitea` 28.5.0** on Red Hat's hardened git image: official signed binary, GnuPG, built-in SSH and LFS;
  settings from `GITEA__*` variables (and `__FILE` for Secrets).
- **New `moodle-fpm` 4.5.17 (LTS)** on PHP 8.3: no Composer step (libraries ship in `lib/`), web root is the whole code
  folder, so the nginx site denies `config.php`, `lib/db/`, `admin/cli/` and other internal paths.
- **Split PHP build:** new `php` 8.5.14 image (Red Hat's hardened PHP command line plus the common extensions, shell
  removed) is built first; `php-fpm` 8.5.14 revision 2 is built on top of it and adds only Red Hat's hardened
  `php-fpm` package and the FPM settings Red Hat uses in its own PHP-FPM image. All PHP apps rebuilt on it.
- **New PHP apps on `php-fpm` 8.5:** `wordpress-fpm` 7.2 (WP-CLI), `drupal-fpm` 11.5.1 (Drush; Drupal 12 waits for a
  stable Drush), `joomla-fpm` 6.2.2, `matomo-fpm` 6.0.1, `mediawiki-fpm` 1.47.1, `phpmyadmin-fpm` 5.2.3,
  `snipeit-fpm` 8.8.7 and `roundcube-fpm` 1.7.7. Each has a shell-free install command where the app allows one;
  Matomo, MediaWiki, phpMyAdmin and Roundcube downloads are checked against the release signature.
- **All PHP app images:** the start-up scripts drop Kubernetes service-link variables before starting PHP. A Service
  named like a setting (`drupal-db` sets `DRUPAL_DB_PORT=tcp://...`, `redis` sets `REDIS_PORT`, `db` sets
  `DB_PORT`) no longer overrides it. Values you set yourself are kept. Moodle's settings ignore them the same way.
- **New `php-fpm` 8.5.14**, built on Red Hat Hardened Images (`registry.access.redhat.com/hi/php`): no shell, no
  package manager. Adds Red Hat's hardened extension packages, redis and apcu from PECL source, and the PHP CLI.
- **moodle-fpm, glpi-fpm, limesurvey-fpm, nextcloud-fpm (revision 2)** moved to `php-fpm` 8.5. Start-up scripts
  rewritten in PHP (the images have no shell); default user 65532.
- **moodle-fpm:** the build now installs Moodle's third-party libraries (59 Composer packages, `vendor/`), which the
  Moodle 5.3 release does not ship.
- **nextcloud-fpm:** the optional `imagick` module is no longer included (Red Hat's hardened repository has no
  ImageMagick); Nextcloud lists it as information only.
- **Renamed:** `moodle` to `moodle-fpm`, `glpi` to `glpi-fpm`, `limesurvey` to `limesurvey-fpm`, `nextcloud` to
  `nextcloud-fpm` (PHP-FPM only; the generic `nginx` image serves them).
- **gotenberg, gotenberg-chromium (revision 2):** moved from Fedora to UBI 10 minimal. Chromium headless shell from
  Chrome for Testing, LibreOffice from The Document Foundation's signed RPMs. 1.4 GB and 630 MB (were 2.1 and 1.2 GB).
- **New:** `solr` 9.11.0 and `ckan` 2.12.2.

## 2026-12-21

- First images: nginx, valkey, memcached, haproxy, traefik, nats, seaweedfs, livekit, kube-tools, keycloak, xwiki,
  cryptpad, collabora, openproject, openproject-hocuspocus, synapse, element-web, jitsi-web, jitsi-prosody,
  jitsi-jicofo, jitsi-jvb, postfix, clamav, clamav-icap, gotenberg, gotenberg-chromium.
