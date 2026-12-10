---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/gke
---

# gcloud dataproc clusters gke

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc clusters gke create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the second `--pools` value of the last example uses the role names `spark-driver` and `spark-executor` that the `--pools` description lists (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc clusters gke create - create a GKE-based virtual cluster

SYNOPSIS
    gcloud dataproc clusters gke create (CLUSTER : --region=REGION)
        --spark-engine-version=SPARK_ENGINE_VERSION
        (--gke-cluster=GKE_CLUSTER
          : --gke-cluster-location=GKE_CLUSTER_LOCATION) [--async]
        [--namespace=NAMESPACE] [--pools=[KEY=VALUE[;VALUE],...]]
        [--properties=[PREFIX:PROPERTY=VALUE,...]] [--setup-workload-identity]
        [--staging-bucket=STAGING_BUCKET]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER
          : --history-server-cluster-region=HISTORY_SERVER_CLUSTER_REGION]
        [--metastore-service=METASTORE_SERVICE
          : --metastore-service-location=METASTORE_SERVICE_LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a GKE-based virtual cluster.

EXAMPLES
    Create a Dataproc on GKE cluster in us-central1 on a GKE cluster in the
    same project and region with default values:

        $ gcloud dataproc clusters gke create CLUSTER_ID \
            --region=us-central1 --gke-cluster=my-gke-cluster \
            --spark-engine-version=latest --pools='name=dp,roles=default' \
            --project=PROJECT_ID

    Create a Dataproc on GKE cluster in us-central1 on a GKE cluster in the
    same project and zone us-central1-f with default values:

        $ gcloud dataproc clusters gke create CLUSTER_ID \
            --region=us-central1 --gke-cluster=my-gke-cluster \
            --gke-cluster-location=us-central1-f \
            --spark-engine-version=3.1 --pools='name=dp,roles=default' \
            --project=PROJECT_ID

    Create a Dataproc on GKE cluster in us-central1 with machine type
    'e2-standard-4', autoscaling 5-15 nodes per zone.

        $ gcloud dataproc clusters gke create CLUSTER_ID \
            --region='us-central1' \
            --gke-cluster='projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID' --spark-engine-version=dataproc-1.5 \
            --pools='name=dp-default,roles=default,machineType=e2-standard-4,min=5,max=15' \
            --project=PROJECT_ID

    Create a Dataproc on GKE cluster in us-central1 with two distinct node
    pools.

        $ gcloud dataproc clusters gke create CLUSTER_ID \
            --region='us-central1' --gke-cluster='my-gke-cluster' \
            --spark-engine-version='dataproc-2.0' \
            --pools='name=dp-default,roles=default,machineType=e2-standard-4' \
            --project=PROJECT_ID \
            --pools='name=workers,roles=spark-driver;spark-executor,machineType=n2-standard-8

POSITIONAL ARGUMENTS
     Cluster resource - The name of the cluster to create. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the cluster. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

REQUIRED FLAGS
     --spark-engine-version=SPARK_ENGINE_VERSION
        The version of the Spark engine to run on this cluster.

     Gke cluster resource - The GKE cluster to install the Dataproc cluster on.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --gke-cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --gke-cluster=GKE_CLUSTER
          ID of the gke-cluster or fully qualified identifier for the
          gke-cluster.

          To set the gke-cluster attribute:
          + provide the argument --gke-cluster on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --gke-cluster-location=GKE_CLUSTER_LOCATION
          GKE region for the gke-cluster.

          To set the gke-cluster-location attribute:
          + provide the argument --gke-cluster on the command line with a
            fully specified name;
          + provide the argument --gke-cluster-location on the command line;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --namespace=NAMESPACE
        The name of the Kubernetes namespace to deploy Dataproc system
        components in. This namespace does not need to exist.

     --pools=[KEY=VALUE[;VALUE],...]
        Each --pools flag represents a GKE node pool associated with the
        virtual cluster. It is comprised of a CSV in the form
        KEY=VALUE[;VALUE], where certain keys may have multiple values.

        The following KEYs must be specified:

            -----------------------------------------------------------------------------------------------------------
            KEY    Type             Example                  Description
            ------ ---------------- ------------------------ ----------------------------------------------------------
            name   string           `my-node-pool`          Name of the node pool.

            roles  repeated string  `default;spark-driver`  Roles that this node pool should perform. Valid values are
                                                             `default`, `controller`, `spark-driver`, `spark-executor`.
            -----------------------------------------------------------------------------------------------------------

        The following KEYs may be specified:

            ----------------------------------------------------------------------------------------------------------------------------------------------------------------
            KEY                Type             Example                                       Description
            --------------- ---------------- --------------------------------------------- ---------------------------------------------------------------------------------
            machineType        string           `n1-standard-8`                               Compute Engine machine type to use.

            preemptible        boolean          `false`                                       If true, then this node pool uses preemptible VMs.
                                                                                              This cannot be true on the node pool with the `controllers` role
                                                                                              (or `default` role if `controllers` role is not specified).

            localSsdCount      int              `2`                                           The number of local SSDs to attach to each node.

            accelerator        repeated string  `nvidia-tesla-a100=1`                         Accelerators to attach to each node. In the format NAME=COUNT.

            minCpuPlatform     string           `Intel Skylake`                               Minimum CPU platform for each node.

            bootDiskKmsKey     string           `projects/project-id/locations/us-central1    The Customer Managed Encryption Key (CMEK) used to encrypt
                                                /keyRings/keyRing-name/cryptoKeys/key-name`   the boot disk attached to each node in the node pool.

            locations          repeated string  `us-west1-a;us-west1-c`                       Zones within the location of the GKE cluster.
                                                                                              All `--pools` flags for a Dataproc cluster must have identical locations.

            min                int              `0`                                           Minimum number of nodes per zone that this node pool can scale down to.

            max                int              `10`                                          Maximum number of nodes per zone that this node pool can scale up to.
            ----------------------------------------------------------------------------------------------------------------------------------------------------------------

     --properties=[PREFIX:PROPERTY=VALUE,...]
        Specifies configuration properties for installed packages, such as
        Spark. Properties are mapped to configuration files by specifying a
        prefix, such as "core:io.serializations".

     --setup-workload-identity
        Sets up the GKE Workload Identity for your Dataproc on GKE cluster.
        Note that running this requires elevated permissions as it will
        manipulate IAM policies on the Google Service Accounts that will be
        used by your Dataproc on GKE cluster.

     --staging-bucket=STAGING_BUCKET
        The Cloud Storage bucket to use to stage job dependencies,
        miscellaneous config files, and job driver console output when using
        this cluster.

     History server cluster resource - A Dataproc Cluster created as a History
     Server, see
     https://cloud.google.com/dataproc/docs/concepts/jobs/history-server The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --history-server-cluster on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --history-server-cluster=HISTORY_SERVER_CLUSTER
        ID of the history-server-cluster or fully qualified identifier for the
        history-server-cluster.

        To set the history-server-cluster attribute:
        * provide the argument --history-server-cluster on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --history-server-cluster-region=HISTORY_SERVER_CLUSTER_REGION
        Compute Engine region for the history-server-cluster. It must be the
        same region as the Dataproc cluster that is being created.

        To set the history-server-cluster-region attribute:
        * provide the argument --history-server-cluster on the command line
          with a fully specified name;
        * provide the argument --history-server-cluster-region on the command
          line;
        * provide the argument --region on the command line;
        * set the property dataproc/region.

     Metastore service resource - Dataproc Metastore Service to be used as an
     external metastore. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --metastore-service on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --metastore-service=METASTORE_SERVICE
        ID of the metastore-service or fully qualified identifier for the
        metastore-service.

        To set the metastore-service attribute:
        * provide the argument --metastore-service on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --metastore-service-location=METASTORE_SERVICE_LOCATION
        Dataproc Metastore location for the metastore-service.

        To set the metastore-service-location attribute:
        * provide the argument --metastore-service on the command line with a
          fully specified name;
        * provide the argument --metastore-service-location on the command
          line;
        * provide the argument --region on the command line;
        * set the property dataproc/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc clusters gke create

        $ gcloud beta dataproc clusters gke create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud dataproc clusters gke create CLUSTER_ID \
    --region='us-central1' \
    --gke-cluster='projects/PROJECT_ID/locations/us-central1/clusters/CLUSTER_ID' \
    --spark-engine-version=dataproc-1.5 \
    --pools='name=dp-default,roles=default,machineType=e2-standard-4,min=5,max=15' \
    --project=PROJECT_ID

gcloud dataproc clusters gke create CLUSTER_ID \
    --region='us-central1' \
    --gke-cluster='my-gke-cluster' \
    --spark-engine-version='dataproc-2.0' \
    --pools='name=dp-default,roles=default,machineType=e2-standard-4' \
    --pools='name=workers,roles=spark-driver;spark-executor,machineType=n2-standard-8' \
    --project=PROJECT_ID
```

### gcloud beta dataproc clusters gke create

```text
NAME
    gcloud beta dataproc clusters gke create - create a GKE-based virtual
        cluster

SYNOPSIS
    gcloud beta dataproc clusters gke create (CLUSTER : --region=REGION)
        --spark-engine-version=SPARK_ENGINE_VERSION
        (--gke-cluster=GKE_CLUSTER
          : --gke-cluster-location=GKE_CLUSTER_LOCATION) [--async]
        [--namespace=NAMESPACE] [--pools=[KEY=VALUE[;VALUE],...]]
        [--properties=[PREFIX:PROPERTY=VALUE,...]] [--setup-workload-identity]
        [--staging-bucket=STAGING_BUCKET]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER
          : --history-server-cluster-region=HISTORY_SERVER_CLUSTER_REGION]
        [--metastore-service=METASTORE_SERVICE
          : --metastore-service-location=METASTORE_SERVICE_LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc clusters gke create

```text
NAME
    gcloud alpha dataproc clusters gke create - create a GKE-based virtual
        cluster

SYNOPSIS
    gcloud alpha dataproc clusters gke create (CLUSTER : --region=REGION)
        --spark-engine-version=SPARK_ENGINE_VERSION
        (--gke-cluster=GKE_CLUSTER
          : --gke-cluster-location=GKE_CLUSTER_LOCATION) [--async]
        [--namespace=NAMESPACE] [--pools=[KEY=VALUE[;VALUE],...]]
        [--properties=[PREFIX:PROPERTY=VALUE,...]] [--setup-workload-identity]
        [--staging-bucket=STAGING_BUCKET]
        [--history-server-cluster=HISTORY_SERVER_CLUSTER
          : --history-server-cluster-region=HISTORY_SERVER_CLUSTER_REGION]
        [--metastore-service=METASTORE_SERVICE
          : --metastore-service-location=METASTORE_SERVICE_LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc clusters gke create` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud dataproc clusters gke create` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the cluster. |
| `gcloud dataproc clusters gke create` | `--spark-engine-version=SPARK_ENGINE_VERSION` | REQUIRED FLAGS | The version of the Spark engine to run on this cluster. |
| `gcloud dataproc clusters gke create` | `--gke-cluster=GKE_CLUSTER` | REQUIRED FLAGS | ID of the gke-cluster or fully qualified identifier for the gke-cluster. |
| `gcloud dataproc clusters gke create` | `--gke-cluster-location=GKE_CLUSTER_LOCATION` | REQUIRED FLAGS | GKE region for the gke-cluster. |
| `gcloud dataproc clusters gke create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataproc clusters gke create` | `--namespace=NAMESPACE` | OPTIONAL FLAGS | The name of the Kubernetes namespace to deploy Dataproc system components in. |
| `gcloud dataproc clusters gke create` | `--pools=[KEY=VALUE[;VALUE],...]` | OPTIONAL FLAGS | Each --pools flag represents a GKE node pool associated with the virtual cluster. |
| `gcloud dataproc clusters gke create` | `--properties=[PREFIX:PROPERTY=VALUE,...]` | OPTIONAL FLAGS | Specifies configuration properties for installed packages, such as Spark. |
| `gcloud dataproc clusters gke create` | `--setup-workload-identity` | OPTIONAL FLAGS | Sets up the GKE Workload Identity for your Dataproc on GKE cluster. |
| `gcloud dataproc clusters gke create` | `--staging-bucket=STAGING_BUCKET` | OPTIONAL FLAGS | The Cloud Storage bucket to use to stage job dependencies, miscellaneous config files, and job driver console output when using this cluster. |
| `gcloud dataproc clusters gke create` | `--history-server-cluster=HISTORY_SERVER_CLUSTER` | OPTIONAL FLAGS | ID of the history-server-cluster or fully qualified identifier for the history-server-cluster. |
| `gcloud dataproc clusters gke create` | `--history-server-cluster-region=HISTORY_SERVER_CLUSTER_REGION` | OPTIONAL FLAGS | Compute Engine region for the history-server-cluster. |
| `gcloud dataproc clusters gke create` | `--metastore-service=METASTORE_SERVICE` | OPTIONAL FLAGS | ID of the metastore-service or fully qualified identifier for the metastore-service. |
| `gcloud dataproc clusters gke create` | `--metastore-service-location=METASTORE_SERVICE_LOCATION` | OPTIONAL FLAGS | Dataproc Metastore location for the metastore-service. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs: the last `gcloud dataproc clusters gke create` example passes `--pools='name=workers,roles=spark-drivers;spark-executors,machineType=n2-standard-8'`, with the role names in the plural, while the `--pools` description on this page says "Valid values are `default`, `controller`, `spark-driver`, `spark-executor`."; `_GkeNodePoolTargetParser._SplitRoles()` in `command_lib/dataproc/gke_clusters.py` of Google Cloud CLI 593.0.0 accepts only those names and rejects the plural ones ('Invalid value for [--pools]: Unrecognized role "spark-drivers".'). This page writes `roles=spark-driver;spark-executor` in the example and its runnable form (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Deprecated version in an example: the example that passes `--spark-engine-version='dataproc-2.0'` uses Dataproc on GKE runtime version 2.0; the Managed Service for Apache Spark release notes (September 03, 2024) say "Dataproc on GKE runtime versions 2.0 (Spark 3.1) is deprecated." (https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28); the `--spark-engine-version=3.1` example names Spark 3.1, the Spark version of that runtime in the same release note. The examples are kept as in the help; for a new cluster, choose a version that the Dataproc on GKE versions page (https://docs.cloud.google.com/managed-spark/docs/guides/dpgke/gke-versions) does not mark as deprecated.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the last example wraps the second `--pools` value inside its single quotes and has no closing quote (`machin\` + `eType=n2-standard-8` at the end), so the shell waits for the end of the string; the runnable form joins the value and closes the quote.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/gke (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
