# spark 4.3

Apache Spark 4.3.0 (Hadoop 3 build, Scala 2.13) with PySpark, on Red Hat's hardened OpenJDK 21 runtime (Red Hat
Hardened Images).
- **Source:** the official binary release, SHA-512 pinned. Its ASF GPG signature was checked when the version was
  added (key `FD3E 8494 2E5E 6106 235A 1D25 BD35 6A9F 8740 E4FF`).
- **Entrypoint:** Spark's own Kubernetes entrypoint (`/opt/entrypoint.sh`, with `tini`), unchanged, so
  `spark-submit --master k8s://...` starts drivers and executors from this image.
- **Added packages,** from Red Hat's Hummingbird repository: bash, coreutils, procps-ng, tini, findutils, grep, sed,
  gawk, hostname and Python 3 (Spark's scripts need a shell).
- No package manager; runs as any UID with a read-only root.

| Path | What |
|---|---|
| `/opt/spark` | Spark (`SPARK_HOME`); examples in `/opt/spark/examples` |
| `/opt/spark/work-dir` | Working directory: mount an `emptyDir` with a read-only root |
| `/tmp` | Writable: mount an `emptyDir` |

## Run on OpenShift

The driver needs a service account that may manage pods, services, ConfigMaps and PVCs, and, since Spark 4,
**NetworkPolicies** (`networking.k8s.io`) in its project:

```
spark-submit --master k8s://https://kubernetes.default.svc:443 --deploy-mode cluster \
  --conf spark.kubernetes.container.image=quay.io/hygorhernane/spark:4.3 \
  --conf spark.kubernetes.authenticate.driver.serviceAccountName=spark \
  --class org.apache.spark.examples.SparkPi local:///opt/spark/examples/jars/spark-examples_2.13-4.3.0.jar
```

Python jobs run the same way with a `local:///path/to/job.py` file. The Spark Kubernetes Operator (Kubeflow) can
use this image too.

## Build

```
hack/build.sh apps/spark/4.3
```

Tested on this machine (SparkPi in Scala and PySpark in local mode, random UID, read-only root) and on OpenShift
(spark-submit in cluster mode, driver plus 2 executors, Scala and Python, `restricted-v2`).
