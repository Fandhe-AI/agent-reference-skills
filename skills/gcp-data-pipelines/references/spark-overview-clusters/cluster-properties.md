---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/cluster-properties
---

# Cluster properties

Cluster properties modify open source configuration files (YARN, HDFS, Spark and others) through file prefixes, and configure Managed Service for Apache Spark itself through the `dataproc:` prefix. They are set with the `--properties` flag of `gcloud dataproc clusters create`.

## Signature / Usage

### Format

```text
file_prefix1:property1=value1,file_prefix2:property2=value2,...
```

If a comma is included in a property value, change the delimiter with `^delimiter^` at the start of the list (see gcloud topic escaping):

```bash
--properties ^#^file_prefix1:property1=part1,part2#file_prefix2:property2=value2
```

Specify Boolean values directly as lowercase `true` or `false`.

### Set a property at cluster creation

```bash
--properties 'spark:spark.master=spark://example.com'
```

Several properties in one or more files:

```bash
--properties 'spark:spark.master=spark://example.com,hdfs:dfs.hosts=/foo/bar/baz'
```

REST (`SoftwareConfig.properties` in a `clusters.create` request):

```text
"properties": {
  "spark:spark.executor.memory": "10g"
}
```

To see the REST body a gcloud command builds, add `--log-http`:

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --properties=spark:spark.executor.memory=10g \
    --log-http \
    other args ...
```

### Set a Managed Service for Apache Spark property

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --properties=dataproc:efm.spark.shuffle=primary-worker \
    other args ...
```

### Job properties (no file prefix)

```text
gcloud dataproc jobs submit spark \
    --region=REGION \
    --properties=spark.executor.memory=4g \
    other args ...
```

```text
gcloud dataproc jobs submit JOB_TYPE \
    --region=REGION \
    --properties-file=PROPERTIES_FILE \
    other args ...
```

`PROPERTIES_FILE` is a set of line-delimited `key`=`value` pairs (`java.util.Properties` format). Job properties are written without file prefixes, as in the `--properties=spark.executor.memory=4g` example above; prefixed keys such as `dataproc:conda.env.config.uri` and `capacity-scheduler:yarn.scheduler.capacity.root.adhoc.capacity` are cluster properties, set with `--properties` when you create the cluster (see [Set a property at cluster creation](#set-a-property-at-cluster-creation)). Example job properties file:

Adapted (not in the official docs): a job properties file uses keys without file prefixes, so the two `spark:` keys are written without the `spark:` prefix and the cluster-only `dataproc:conda.env.config.uri` and `capacity-scheduler:...` lines are left out (see Notes).

```text
 spark.history.fs.logDirectory=gs://some-bucket
 spark.eventLog.dir=gs://some-bucket
```

## Options / Props

### File-prefixed properties

| File prefix | File | File purpose |
|---|---|---|
| capacity-scheduler | capacity-scheduler.xml | Hadoop YARN Capacity Scheduler configuration |
| core | core-site.xml | Hadoop general configuration |
| distcp | distcp-default.xml | Hadoop Distributed Copy configuration |
| flink | flink-conf.yaml | Flink configuration |
| flink-log4j | log4j.properties | Log4j settings file |
| hadoop-env | hadoop-env.sh | Hadoop specific environment variables |
| hadoop-log4j | log4j.properties | Log4j settings file |
| hbase | hbase-site.xml | HBase configuration |
| hbase-log4j | log4j.properties | Log4j settings file |
| hdfs | hdfs-site.xml | Hadoop HDFS configuration |
| hive | hive-site.xml | Hive configuration |
| hive-log4j2 | hive-log4j2.properties | Log4j settings file |
| hudi | hudi-default.conf | Hudi configuration |
| mapred | mapred-site.xml | Hadoop MapReduce configuration |
| mapred-env | mapred-env.sh | Hadoop MapReduce specific environment variables |
| pig | pig.properties | Pig configuration |
| pig-log4j | log4j.properties | Log4j settings file |
| presto | config.properties | Presto configuration |
| presto-jvm | jvm.config | Presto specific JVM configuration |
| spark | spark-defaults.conf | Spark configuration |
| spark-env | spark-env.sh | Spark specific environment variables |
| spark-log4j | log4j.properties | Log4j settings file |
| tez | tez-site.xml | Tez configuration |
| webcat-log4j | webhcat-log4j2.properties | Log4j settings file |
| yarn | yarn-site.xml | Hadoop YARN configuration |
| yarn-env | yarn-env.sh | Hadoop YARN specific environment variables |
| zeppelin | zeppelin-site.xml | Zeppelin configuration |
| zeppelin-env | zeppelin-env.sh | Zeppelin specific environment variables (Optional Component only) |
| zeppelin-log4j | log4j.properties | Log4j settings file |
| zookeeper | zoo.cfg | Zookeeper configuration |
| zookeeper-log4j | log4j.properties | Log4j settings file |

### Managed Service for Apache Spark properties

| Property | Values | Description |
|---|---|---|
| agent.process.threads.job.min | `number` | Minimum threads in the pool that runs user job drivers concurrently, for fast startup (default: 10). |
| agent.process.threads.job.max | `number` | Maximum threads in that pool, limiting maximum job concurrency (default: 100). |
| am.primary_only | `true` or `false` | `true` prevents the application master from running on preemptible workers. Only with 1.2 and higher. Default `false`. |
| conda.env.config.uri | `gs://<path>` | Cloud Storage location of a Conda environment config file; a new Conda environment is created and activated (default: `empty`). |
| conda.packages | Conda packages | Comma-separated Conda packages with versions installed in the `base` Conda environment (default: `empty`). |
| dataproc.allow.zero.workers | `true` or `false` | Set in a `clusters.create` `SoftwareConfig` to create a Single node cluster (default workers 2 to 0, worker components on the master). Also possible from the console or CLI by setting workers to `0`. |
| dataproc.alpha.master.nvdimm.size.gb | 1500-6500 | Creates a master with Intel Optane DC Persistent memory. Optane VMs only in `us-central1-f` zones, only with `n1-highmem-96-aep`, only under whitelisted projects. |
| dataproc.alpha.worker.nvdimm.size.gb | 1500-6500 | Same for workers, with the same restrictions. (The source writes the prefix of this row as `dataproc:`.) |
| dataproc.await-new-workers-service-registration | `true` or `false` | Images 2.0.49+. Default `false`. `true` waits for new primary workers to register service leaders (HDFS NameNode, YARN ResourceManager) during creation or scale-up; a worker that fails gets `FAILED` status and is removed when scaling up, or at creation if `--action-on-failed-primary-workers=DELETE` / `actionOnFailedPrimaryWorkers=DELETE` was given. |
| dataproc.beta.secure.multi-tenancy.user.mapping | user-to-service account mappings | Mapped users can submit interactive workloads with isolated user identities (service-account-based secure multi-tenancy). |
| dataproc.cluster.caching.enabled | `true` or `false` | Cluster caches Cloud Storage data accessed by Spark jobs (default: `false`). |
| dataproc.cluster-ttl.consider-yarn-activity | `true` or `false` | `true`: scheduled deletion considers YARN and Jobs API activity for idle time; `false`: Jobs API only (default: `true`). |
| dataproc.conscrypt.provider.enable | `true` or `false` | Conscrypt as primary Java security provider. Enabled by default in 1.2 and higher, disabled in 1.0/1.1. |
| dataproc.cooperative.multi-tenancy.user.mapping | user-to-service account mappings | Comma-separated mappings; on job submit the cluster impersonates the mapped service account for Cloud Storage connector access. Requires Cloud Storage connector `2.1.4` or higher (default: `empty`). |
| dataproc.control.max.assigned.job.tasks | `100` | Limits concurrent tasks on the master; extra jobs queue. A default task limit above `100` (the default) is not recommended (master out-of-memory). |
| dataproc:hudi.version | Hudi version | Hudi version for the optional Hudi component. Set by the service for image compatibility; a user value can make cluster creation fail if incompatible. |
| dataproc.lakehouse.catalog.CATALOG_NAME | `projects/PROJECT_ID/catalogs/CATALOG_ID` | Registers a Lakehouse runtime catalog under `CATALOG_NAME` and generates the Apache Iceberg REST catalog Spark properties. |
| dataproc.lakehouse.defaultCatalog | `standard-lh-catalog-REGION` or `projects/PROJECT_ID/catalogs/CATALOG_ID` | Default Lakehouse runtime catalog for the cluster; defaults to `standard-lh-catalog-REGION` on `4.0` and later images. For catalog auto-loading and catalog management with Spark SQL on `2.3` and later clusters with `--optional-components=ICEBERG`, set `spark:spark.dataproc.lakehouse.project` (and optionally `spark:spark.dataproc.lakehouse.catalog.sql.enabled`). |
| dataproc.lineage.enabled | `true` | Enables data lineage for Spark jobs. |
| dataproc.localssd.mount.enable | `true` or `false` | Mount local SSDs as Hadoop/Spark temp and HDFS data directories (default: `true`). |
| dataproc.logging.extended.enabled | `true` or `false` | Cloud Logging for `knox`, `zeppelin`, `ranger-usersync`, `jupyter_notebook`, `jupyter_kernel_gateway`, `spark-history-server` (default: `true`). |
| dataproc.logging.stackdriver.enable | `true` or `false` | Enables Cloud Logging (default: `true`); charges apply. |
| dataproc.logging.stackdriver.job.driver.enable | `true` or `false` | Job driver logs in Cloud Logging (default: `false`). |
| dataproc.logging.stackdriver.job.yarn.container.enable | `true` or `false` | YARN container logs in Cloud Logging (default: `false`). |
| dataproc.logging.syslog.enabled | `true` or `false` | VM syslogs in Cloud Logging (default: `true`). |
| dataproc.master.custom.init.actions.mode | `RUN_BEFORE_SERVICES` or `RUN_AFTER_SERVICES` | 2.0+ images: `RUN_AFTER_SERVICES` runs master init actions after HDFS and HDFS-dependent services (HBase, Hive Server2, Ranger, Solr, Spark and MapReduce history servers) are initialized (default: `RUN_BEFORE_SERVICES`). |
| dataproc.monitoring.stackdriver.enable | `true` or `false` | Enables the Monitoring agent (default: `false`). Deprecated; see "Enable custom metric collection" for OSS metric collection. |
| dataproc.scheduler.driver-size-mb | `number` | Average driver memory footprint that determines maximum concurrent jobs. Default `1`GB; a smaller value such as `256` may suit Spark jobs. |
| dataproc.scheduler.job-submission-rate | `number` | Jobs are throttled above this rate. Default `1.0` QPS. |
| dataproc.scheduler.max-concurrent-jobs | `number` | Maximum concurrent jobs. If unset at creation: `max((masterMemoryMb - 3584) / masterMemoryMbPerJob, 5)`; `masterMemoryMbPerJob` is `1024` by default, set by `dataproc:dataproc.scheduler.driver-size-mb`. |
| dataproc.scheduler.max-memory-used | `number` | Maximum RAM use; above it new jobs cannot be scheduled. Default `0.9`; `1.0` disables master-memory-utilization throttling. |
| dataproc.scheduler.min-free-memory.mb | `number` | Minimum free memory (MB) for the driver to schedule another job. Default `256` MB. |
| dataproc.snap.enabled | `true` or `false` | Ubuntu Snap daemon; default `true`. `false` disables auto refresh only. Applies to 1.4.71, 1.5.46, 2.0.20 and newer Ubuntu images. |
| dataproc.worker.custom.init.actions.mode | `RUN_BEFORE_SERVICES` | Pre-2.0 images: not set by default, user can set. 2.0+ images: set and cannot be passed or changed. |
| dataproc.yarn.orphaned-app-termination.enable | `true` or `false` | Default `true`. Set `false` to stop terminating "orphaned" YARN apps (driver exited). Set `false` when using `spark.submit.deployMode=cluster` with `spark.yarn.submit.waitAppCompletion=false`, and for Hive jobs. |
| diagnostic.capture.enabled | `true` or `false` | Collect cluster checkpoint diagnostic data (default: `true`). |
| diagnostic.capture.access | `GOOGLE_DATAPROC_DIAGNOSE` | Share checkpoint diagnostic data in Cloud Storage with support (default: not set). |
| docker.additional.registries | comma-separated registry or repository prefixes | Additional trusted Docker registry or repository prefixes added to YARN's `docker.trusted.registries` with Docker on YARN, on image versions with the Docker on YARN hardening update (see Notes). |
| efm.spark.shuffle | `primary-worker` | Spark shuffle data written to primary workers (Enhanced Flexibility Mode). |
| job.history.to-gcs.enabled | `true` or `false` | Persist MapReduce and Spark history files to the temp bucket (default: `true` for images 1.5+). Locations overridable via `mapreduce.jobhistory.done-dir`, `mapreduce.jobhistory.intermediate-done-dir`, `spark.eventLog.dir`, `spark.history.fs.logDirectory`. |
| jobs.file-backed-output.enable | `true` or `false` | Pipe job output to files in `/var/log/google-dataproc-job`; must be `true` for job driver logging in Cloud Logging (default: `true`). |
| jupyter.listen.all.interfaces | `true` or `false` | Default for images 1.3+ is `false` (only `localhost` with Component Gateway enabled; Component Gateway not required for 2.0+ images). `true` allows all connections. |
| jupyter.notebook.gcs.dir | `gs://<dir-path>` | Cloud Storage location for Jupyter notebooks. |
| kerberos.beta.automatic-config.enable | `true` or `false` | `true`: no need for `--kerberos-root-principal-password` and `--kerberos-kms-key-uri` (default: `false`). |
| kerberos.cross-realm-trust.admin-server | `hostname/address` | Remote admin server (often the KDC). |
| kerberos.cross-realm-trust.kdc | `hostname/address` | Remote KDC. |
| kerberos.cross-realm-trust.realm | `realm name` | UPPERCASE ASCII realm, usually the DNS domain in UPPERCASE. |
| kerberos.cross-realm-trust.shared-password.uri | `gs://<dir-path>` | KMS-encrypted shared password. |
| kerberos.kdc.db.key.uri | `gs://<dir-path>` | KMS-encrypted KDC database master key. |
| kerberos.key.password.uri | `gs://<dir-path>` | KMS-encrypted password of the key in the keystore. |
| kerberos.keystore.password.uri | `gs://<dir-path>` | KMS-encrypted keystore password. |
| kerberos.keystore.uri (1) | `gs://<dir-path>` | Keystore with the wildcard certificate and private key used by nodes. |
| kerberos.kms.key.uri | `KMS key URI` | KMS key to decrypt the root password, e.g. `projects/project-id/locations/region/keyRings/key-ring/cryptoKeys/key`. |
| kerberos.root.principal.password.uri | `gs://<dir-path>` | KMS-encrypted Kerberos root principal password. |
| kerberos.tgt.lifetime.hours | `hours` | Max life time of the ticket granting ticket. |
| kerberos.truststore.password.uri | `gs://<dir-path>` | KMS-encrypted truststore password. |
| kerberos.truststore.uri (2) | `gs://<dir-path>` | KMS-encrypted trust store with trusted certificates. |
| pip.packages | Pip packages | Comma-separated Pip packages with versions installed in the `base` Conda environment (default: `empty`). |
| ranger.kms.key.uri | `KMS key URI` | KMS key to decrypt the Ranger admin user password. |
| ranger.admin.password.uri | `gs://<dir-path>` | KMS-encrypted Ranger admin password. |
| ranger.db.admin.password.uri | `gs://<dir-path>` | KMS-encrypted Ranger database admin password. |
| ranger.cloud-sql.instance.connection.name | `cloud sql instance connection name` | For example `project-id:region:name.` |
| ranger.cloud-sql.root.password.uri | `gs://<dir-path>` | KMS-encrypted Cloud SQL root password. |
| ranger.cloud-sql.use-private-ip | `true` or `false` | Use private IP to the Cloud SQL instance (default `false`). |
| solr.gcs.path | `gs://<dir-path>` | Solr home directory in Cloud Storage. |
| startup.component.service-binding-timeout.hadoop-hdfs-namenode | `seconds` | Time the startup script waits for the NameNode to bind ports; maximum recognized value 1800 seconds (30 minutes). |
| startup.component.service-binding-timeout.hive-metastore | `seconds` | Same for hive-metastore; maximum 1800 seconds. |
| startup.component.service-binding-timeout.hive-server2 | `seconds` | Same for hive-server2; maximum 1800 seconds. |
| user-attribution.enabled | `true` or `false` | Attribute a job to the submitting user's identity (default `false`). |
| yarn.docker.enable | `true` or `false` | Enable Docker on YARN (default `false`). |
| yarn.docker.image | `docker image` | Optional image (for example `dataproc:yarn.docker.image=gcr.io/project-id/image:1.0.1`), downloaded and cached on all nodes at creation. |
| yarn.log-aggregation.enabled | `true` or `false` | YARN log aggregation to the cluster temp bucket `dataproc-temp-<REGION>-<PROJECT_NUMBER>-<RANDOM_STRING>` (default `true` for 1.5+). The temp bucket is not deleted with the cluster. Location overridable with `yarn.nodemanager.remote-app-log-dir`. |
| knox: gateway.host | `ip address` | Default for 1.3+ is `127.0.0.1` (localhost only with Component Gateway enabled); can be overridden, for example `0.0.0.0` for all connections. |
| zeppelin: zeppelin.notebook.gcs.dir | `gs://<dir-path>` | Cloud Storage location for Zeppelin notebooks. |
| zeppelin: zeppelin.server.addr | `ip address` | Default for 1.3+ is `127.0.0.1`; overridable, for example `0.0.0.0`. |

## Notes

- Managed Service for Apache Spark properties are specified at cluster creation and cannot be specified or updated after cluster creation. Their prefix is `dataproc` unless stated in the table.
- Footnotes of the Managed Service for Apache Spark properties table: (1) keystore file in Java KeyStore (JKS) format, renamed to `keystore.jks` on VMs; the certificate should be a wildcard certificate applying to each cluster node. (2) Truststore file in JKS format, renamed to `truststore.jks`.
- File-prefixed properties apply at cluster level at creation and cannot be applied afterward; many also apply to individual jobs, where the file prefix is not used.
- Some properties are reserved and cannot be overridden; changing one returns an error at creation. The `--properties` flag cannot modify configuration files not listed. Changes apply before daemons start; an existing property is updated, a missing one is added.
- If you edit a configuration file on a running cluster over SSH, restart the corresponding service (for example `sudo systemctl restart hadoop-yarn-resourcemanager.service` or `yarn rmadmin -refreshQueues` after editing `/etc/hadoop/conf/capacity-scheduler.xml`).
- `capacity-scheduler:yarn.scheduler.capacity.maximum-am-resource-percent` defaults to `0.25` (YARN ApplicationMasters are limited to 25% of cluster resources). If jobs stay in the `ACCEPTED` state while resources are available, increase it at cluster creation or in that file.
- Cancel the `--log-http` command after the JSON body appears if you do not want it to take effect.
- Permissive settings: `jupyter.listen.all.interfaces=true`, `gateway.host=0.0.0.0` and `zeppelin.server.addr=0.0.0.0` open notebook and gateway endpoints to all connections; the defaults restrict them to localhost.
- The source's `dataproc.hudi.version` row is written `dataproc:hudi.version` in the property column; `dataproc.alpha.worker.nvdimm.size.gb` and several rows use `dataproc:` as the prefix. Copied as written.
- Naming: Managed Service for Apache Spark was previously Dataproc; prefixes and property names keep `dataproc`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/cluster-properties (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's example of "a properties file that can be passed to the `--properties-file` flag when submitting a Managed Service for Apache Spark job" lists `dataproc:conda.env.config.uri=gs://some-bucket/environment.yaml`, `spark:spark.history.fs.logDirectory=gs://some-bucket`, `spark:spark.eventLog.dir=gs://some-bucket` and `capacity-scheduler:yarn.scheduler.capacity.root.adhoc.capacity=5`, while the same page says job properties omit the `spark:` prefix. The gcloud 593.0.0 help for `gcloud dataproc jobs submit spark --properties-file` describes "configuration properties for the job" in the form `key1=value1`, and the file prefixes are documented only for `gcloud dataproc clusters create --properties=[PREFIX:PROPERTY=VALUE,...]` (which has no `--properties-file` flag). The example keeps the two Spark keys without the prefix.
- The `yarn.docker.image` example uses a `gcr.io/project-id/...` image path, as the source writes it. Container Registry is shut down: "Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19, as recorded in the gcp-devops skill, which covers Artifact Registry and the transition). Push new images to Artifact Registry; a project `gcr.io` path needs a `gcr.io` repository in Artifact Registry in the same project (https://docs.cloud.google.com/artifact-registry/docs/transition/gcr-repositories, retrieved 2026-11-19, gcp-devops skill).

### Docker on YARN defaults in newer cluster images

- On cluster images `2.2.93`, `2.3.42`, `3.0.8` and `4.0.3` with `yarn.docker.enable=true`, `yarn` is excluded from the `docker` group, containers run as `yarn_docker_user` with restricted capabilities and `no-new-privileges`, networking is limited to `host,none` (`bridge` is disallowed), `/` is excluded from `docker.allowed.rw-mounts`, and `docker.trusted.registries` is scoped to the cluster project.
- Jobs that pull images from other Google Cloud projects or third-party registries must set `dataproc:docker.additional.registries` at cluster creation. No Docker credential helpers are configured for entries added with it, so images in those registries must be publicly readable or authenticated separately. Because its values contain commas, specify an alternate delimiter such as `^#^` in `--properties`. `library`, `library/*` and uppercase Docker Hub namespace or path segments are rejected in `docker.additional.registries` and `yarn.docker.image`, and `@sha256:` digests are rejected in `yarn.docker.image`.
- Source: https://docs.cloud.google.com/managed-spark/docs/release-notes (retrieved 2026-12-24; December 16, 2026 entry)

## Related

- [create-cluster.md](./create-cluster.md)
- [init-actions.md](./init-actions.md)
- [scheduled-deletion.md](./scheduled-deletion.md)
- [gateways.md](./gateways.md)
