# artemis 2.58

Apache Artemis 2.58.0, message broker: AMQP, MQTT, STOMP, JMS, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

The broker is created on the volume at the first start; later changes go in `/var/lib/artemis/broker/etc`.

| Path / port / variable | What |
|---|---|
| `/var/lib/artemis` | Configuration, messages and paging: needs a volume |
| 61616 | All protocols (Core, AMQP, MQTT, STOMP, OpenWire); 5672 AMQP, 1883 MQTT, 61613 STOMP |
| 8161 | Web console |
| `ARTEMIS_USER`, `ARTEMIS_PASSWORD` or `ARTEMIS_PASSWORD_FILE` | Administrator, used only at the first start |
| `ARTEMIS_CREATE_ARGS` | More arguments for `artemis create`, for example `--clustered --cluster-user ...` |

To run brokers through an operator, use ArkMQ (the community version of AMQ Broker).
