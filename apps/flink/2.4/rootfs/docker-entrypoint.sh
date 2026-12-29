#!/bin/bash
# Flink's official entrypoint writes the settings it is given (FLINK_PROPERTIES, JOB_MANAGER_RPC_ADDRESS...) into
# the config folder. With a read-only root that folder isn't writable, so work on a copy in /tmp (FLINK_CONF_DIR).
if [ -z "${FLINK_CONF_DIR:-}" ] && [ ! -w "${FLINK_HOME}/conf" ]; then
  mkdir -p /tmp/flink-conf && cp -rL "${FLINK_HOME}/conf/." /tmp/flink-conf/ && export FLINK_CONF_DIR=/tmp/flink-conf
fi
exec "${FLINK_HOME}/bin/flink-docker-entrypoint.sh" "$@"
