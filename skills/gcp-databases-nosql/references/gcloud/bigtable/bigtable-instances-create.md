---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/create
---

# gcloud bigtable instances create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable instances create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ID`, `CLUSTER_ID_1`, `CLUSTER_ID_2`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud bigtable instances create - create a new Bigtable instance

SYNOPSIS
    gcloud bigtable instances create INSTANCE --display-name=DISPLAY_NAME
        [--async] [--cluster=CLUSTER]
        [--cluster-config=[id=ID,zone=ZONE,[nodes=NODES],
          [node-scaling-factor=NODE_SCALING_FACTOR],[kms-key=KMS_KEY],
          [autoscaling-min-nodes=AUTOSCALING_MIN_NODES,
          autoscaling-max-nodes=AUTOSCALING_MAX_NODES,
          autoscaling-cpu-target=AUTOSCALING_CPU_TARGET,
          autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET],...]]
        [--cluster-num-nodes=CLUSTER_NUM_NODES]
        [--cluster-storage-type=CLUSTER_STORAGE_TYPE; default="ssd"]
        [--cluster-zone=CLUSTER_ZONE] [--edition=EDITION]
        [--instance-type=INSTANCE_TYPE; default="PRODUCTION"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Bigtable instance.

EXAMPLES
    To create an instance with id my-instance-id with a cluster located in
    us-east1-c, run:

        $ gcloud bigtable instances create my-instance-id \
            --display-name="My Instance" \
            --cluster-config=id=ID,zone=us-east1-c \
            --project=PROJECT_ID

    To create an instance with multiple clusters, run:

        $ gcloud bigtable instances create my-instance-id \
            --display-name="My Instance" \
            --cluster-config=id=CLUSTER_ID_1,zone=us-east1-c \
            --cluster-config=id=CLUSTER_ID_2,zone=us-west1-c,nodes=3 \
            --project=PROJECT_ID

    To create an instance with HDD storage and 10 nodes, run:

        $ gcloud bigtable instances create my-hdd-instance \
            --display-name="HDD Instance" --cluster-storage-type=HDD \
            --cluster-config=id=ID,zone=us-east1-c,nodes=10 \
            --project=PROJECT_ID

    To create an instance with edition ENTERPRISE_PLUS, run:

        $ gcloud bigtable instances create my-enterprise-plus-instance \
            --display-name="Enterprise Plus Instance" \
            --edition=ENTERPRISE_PLUS \
            --cluster-config=id=ID,zone=us-east1-c,nodes=1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Instance resource - The instance to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument instance on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       INSTANCE
          ID of the instance or fully qualified identifier for the instance.

          To set the instance attribute:
          + provide the argument instance on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        Friendly name of the instance.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cluster=CLUSTER
        (DEPRECATED) ID of the cluster

        The --cluster argument is deprecated; use --cluster-config instead.

     --cluster-config=[id=ID,zone=ZONE,[nodes=NODES],[node-scaling-factor=NODE_SCALING_FACTOR],[kms-key=KMS_KEY],[autoscaling-min-nodes=AUTOSCALING_MIN_NODES,autoscaling-max-nodes=AUTOSCALING_MAX_NODES,autoscaling-cpu-target=AUTOSCALING_CPU_TARGET,autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET],...]
        Repeatable. Specify cluster config as a key-value dictionary.

        This is the recommended argument for specifying cluster configurations.

        Keys can be:

            *id*: Required. The ID of the cluster.

            *zone*: Required. ID of the zone where the cluster is located. Supported zones are listed at https://cloud.google.com/bigtable/docs/locations.

            *nodes*: The number of nodes in the cluster. Default=1.

            *node-scaling-factor*: The node scaling factor for the cluster. Default=node-scaling-factor-1x. NODE_SCALING_FACTOR must be one of: node-scaling-factor-1x, node-scaling-factor-2x.

            *kms-key*: The Cloud KMS (Key Management Service) cryptokey that will be used to protect the cluster.

            *autoscaling-min-nodes*: The minimum number of nodes for autoscaling.

            *autoscaling-max-nodes*: The maximum number of nodes for autoscaling.

            *autoscaling-cpu-target*: The target CPU utilization percentage for autoscaling. Accepted values are from 10 to 80.

            *autoscaling-storage-target*: The target storage utilization gibibytes per node for autoscaling. Accepted values are from 2560 to 5120 for SSD clusters and 8192 to 16384 for HDD clusters.

        If this argument is specified, the deprecated arguments for configuring
        a single cluster will be ignored, including --cluster, --cluster-zone,
        --cluster-num-nodes.

        See EXAMPLES section.

     --cluster-num-nodes=CLUSTER_NUM_NODES
        (DEPRECATED) Number of nodes to serve.

        The --cluster-num-nodes argument is deprecated; use --cluster-config
        instead.

     --cluster-storage-type=CLUSTER_STORAGE_TYPE; default="ssd"
        Storage class for the cluster. CLUSTER_STORAGE_TYPE must be one of:
        hdd, ssd.

     --cluster-zone=CLUSTER_ZONE
        (DEPRECATED) ID of the zone where the cluster is located. Supported
        zones are listed at https://cloud.google.com/bigtable/docs/locations.

        The --cluster-zone argument is deprecated; use --cluster-config
        instead.

     --edition=EDITION
        The edition of the instance. EDITION must be one of: ENTERPRISE,
        ENTERPRISE_PLUS.

     --instance-type=INSTANCE_TYPE; default="PRODUCTION"
        (DEPRECATED) The type of instance to create.

        The --instance-type argument is deprecated. DEVELOPMENT instances are
        no longer offered. All instances are of type PRODUCTION. INSTANCE_TYPE
        must be one of:

         DEVELOPMENT
            Development instances are low-cost instances meant for development
            and testing only. They do not provide high availability and no
            service level agreement applies.
         PRODUCTION
            Production instances provide high availability and are suitable for
            applications in production. Production instances created with the
            --instance-type argument have 3 nodes if a value is not provided
            for --cluster-num-nodes.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be specified in
        either ID <tag_key_id>=<tag_value_id> or namespace format
        <tag-key-namespaced-name>=<tag-value-short-name>. Example:
        123/environment=production,123/costCenter=marketing

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha bigtable instances create

        $ gcloud beta bigtable instances create
```

### gcloud beta bigtable instances create

```text
NAME
    gcloud beta bigtable instances create - create a new Bigtable instance

SYNOPSIS
    gcloud beta bigtable instances create INSTANCE --display-name=DISPLAY_NAME
        [--async] [--cluster=CLUSTER]
        [--cluster-config=[id=ID,zone=ZONE,[nodes=NODES],
          [node-scaling-factor=NODE_SCALING_FACTOR],[kms-key=KMS_KEY],
          [autoscaling-min-nodes=AUTOSCALING_MIN_NODES,
          autoscaling-max-nodes=AUTOSCALING_MAX_NODES,
          autoscaling-cpu-target=AUTOSCALING_CPU_TARGET,
          autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET],...]]
        [--cluster-num-nodes=CLUSTER_NUM_NODES]
        [--cluster-storage-type=CLUSTER_STORAGE_TYPE; default="ssd"]
        [--cluster-zone=CLUSTER_ZONE] [--edition=EDITION]
        [--instance-type=INSTANCE_TYPE; default="PRODUCTION"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable instances create

```text
NAME
    gcloud alpha bigtable instances create - create a new Bigtable instance

SYNOPSIS
    gcloud alpha bigtable instances create INSTANCE --display-name=DISPLAY_NAME
        [--async] [--cluster=CLUSTER]
        [--cluster-config=[id=ID,zone=ZONE,[nodes=NODES],
          [node-scaling-factor=NODE_SCALING_FACTOR],[kms-key=KMS_KEY],
          [autoscaling-min-nodes=AUTOSCALING_MIN_NODES,
          autoscaling-max-nodes=AUTOSCALING_MAX_NODES,
          autoscaling-cpu-target=AUTOSCALING_CPU_TARGET,
          autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET],...]]
        [--cluster-num-nodes=CLUSTER_NUM_NODES]
        [--cluster-storage-type=CLUSTER_STORAGE_TYPE; default="ssd"]
        [--cluster-zone=CLUSTER_ZONE] [--edition=EDITION]
        [--instance-type=INSTANCE_TYPE; default="PRODUCTION"]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable instances create` | `INSTANCE` | POSITIONAL ARGUMENTS | ID of the instance or fully qualified identifier for the instance. |
| `gcloud bigtable instances create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | Friendly name of the instance. |
| `gcloud bigtable instances create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud bigtable instances create` | `--cluster=CLUSTER` | OPTIONAL FLAGS | (DEPRECATED) ID of the cluster |
| `gcloud bigtable instances create` | `--cluster-config=[id=ID,zone=ZONE,[nodes=NODES],[node-scaling-factor=NODE_SCALING_FACTOR],[kms-key=KMS_KEY],[autoscaling-min-nodes=AUTOSCALING_MIN_NODES,autoscaling-max-nodes=AUTOSCALING_MAX_NODES,autoscaling-cpu-target=AUTOSCALING_CPU_TARGET,autoscaling-storage-target=AUTOSCALING_STORAGE_TARGET],...]` | OPTIONAL FLAGS | Repeatable. |
| `gcloud bigtable instances create` | `--cluster-num-nodes=CLUSTER_NUM_NODES` | OPTIONAL FLAGS | (DEPRECATED) Number of nodes to serve. |
| `gcloud bigtable instances create` | `--cluster-storage-type=CLUSTER_STORAGE_TYPE` | OPTIONAL FLAGS | Storage class for the cluster. Default: "ssd". |
| `gcloud bigtable instances create` | `--cluster-zone=CLUSTER_ZONE` | OPTIONAL FLAGS | (DEPRECATED) ID of the zone where the cluster is located. |
| `gcloud bigtable instances create` | `--edition=EDITION` | OPTIONAL FLAGS | The edition of the instance. |
| `gcloud bigtable instances create` | `--instance-type=INSTANCE_TYPE` | OPTIONAL FLAGS | (DEPRECATED) The type of instance to create. Default: "PRODUCTION". |
| `gcloud bigtable instances create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--cluster-config=key=value,...` are written as placeholders (`ID`; `CLUSTER_ID_1` and `CLUSTER_ID_2` for the two clusters of the multi-cluster example, whose IDs must differ), also in their descriptions.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud bigtable instances create --cluster`: "The --cluster argument is deprecated; use --cluster-config instead."; `gcloud bigtable instances create --cluster-num-nodes`: "The --cluster-num-nodes argument is deprecated; use --cluster-config instead."; `gcloud bigtable instances create --cluster-zone`: "The --cluster-zone argument is deprecated; use --cluster-config instead."; `gcloud bigtable instances create --instance-type`: "The --instance-type argument is deprecated. DEVELOPMENT instances are no longer offered. All instances are of type PRODUCTION.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/instances/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
