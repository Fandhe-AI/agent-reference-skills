---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/upgrade
---

# gcloud container clusters upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container clusters upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container clusters upgrade - upgrade the Kubernetes version of an
        existing container cluster

SYNOPSIS
    gcloud container clusters upgrade NAME [--async]
        [--cluster-version=CLUSTER_VERSION]
        [--control-plane-soak-duration=CONTROL_PLANE_SOAK_DURATION]
        [--image=IMAGE] [--image-project=IMAGE_PROJECT]
        [--image-type=IMAGE_TYPE] [--master] [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrades the Kubernetes version of an existing container cluster.

    This command upgrades the Kubernetes version of the node pools or master of
    a cluster. Note that the Kubernetes version of the cluster's master is also
    periodically upgraded automatically as new releases are available.

    If desired cluster version is omitted, node pool upgrades default to the
    current master version and master upgrades default to the default cluster
    version, which can be found in the server config.

    During node pool upgrades, nodes will be deleted and recreated. While
    persistent Kubernetes resources, such as Pods backed by replication
    controllers, will be rescheduled onto new nodes, a small cluster may
    experience a few minutes where there are insufficient nodes available to
    run all of the scheduled Kubernetes resources.

    Please ensure that any data you wish to keep is stored on a persistent disk
    before upgrading the cluster. Ephemeral Kubernetes resources--in
    particular, Pods without replication controllers--will be lost, while
    persistent Kubernetes resources will get rescheduled.

EXAMPLES
    Upgrade the node pool pool-1 of sample-cluster to the Kubernetes version of
    the cluster's master.

        $ gcloud container clusters upgrade sample-cluster --node-pool=pool-1 \
            --project=PROJECT_ID

    Upgrade the node pool pool-1 of sample-cluster to Kubernetes version
    1.14.7-gke.14:

        $ gcloud container clusters upgrade sample-cluster \
            --node-pool=pool-1 --cluster-version="1.14.7-gke.14" \
            --project=PROJECT_ID

    Upgrade the master of sample-cluster to the default cluster version:

        $ gcloud container clusters upgrade sample-cluster --master \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the cluster to upgrade.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cluster-version=CLUSTER_VERSION
        The GKE release version to which to upgrade the cluster's node pools or
        master.

        If desired cluster version is omitted, node pool upgrades default to
        the current master version and master upgrades default to the default
        cluster version, which can be found in the server config.

        You can find the list of allowed versions for upgrades by running:

            $ gcloud container get-server-config

     --control-plane-soak-duration=CONTROL_PLANE_SOAK_DURATION
        The soak duration for the rollback-able control plane upgrade. It only
        applies to minor version upgrades. Setting this flag will trigger a
        control plane upgrade with emulated version. The cluster is
        rollback-able during the soak period. The soak period can be set
        between 6 hours and 7 days.

     --image=IMAGE
        The Operating System image for the node pool. This is a private
        feature, please contact your Google account team for allowlisting this
        feature.

     --image-project=IMAGE_PROJECT
        The Google Cloud project storing the Operating System image for the
        node pool. This is a private feature, please contact your Google
        account team for allowlisting this feature.

     --image-type=IMAGE_TYPE
        The image type to use for the cluster/node pool. Defaults to
        server-specified.

        Image Type specifies the base OS that the nodes in the cluster/node
        pool will run on. If an image type is specified, that will be assigned
        to the cluster/node pool and all future upgrades will use the specified
        image type. If it is not specified the server will pick the default
        image type.

        The default image type and the list of valid image types are available
        using the following command.

            $ gcloud container get-server-config

     --master
        Upgrade the cluster's master. Node pools cannot be upgraded at the same
        time as the master.

     --node-pool=NODE_POOL
        The node pool to upgrade.

     At most one of these can be specified:

       --location=LOCATION
          Compute zone or region (e.g. us-central1-a or us-central1) for the
          cluster. Overrides the default compute/region or compute/zone value
          for this command invocation. Prefer using this flag over the --region
          or --zone flags.

       --region=REGION
          Compute region (e.g. us-central1) for a regional cluster. Overrides
          the default compute/region property value for this command
          invocation.

       --zone=ZONE, -z ZONE
          Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the
          default compute/zone property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container clusters upgrade

        $ gcloud beta container clusters upgrade
```

### gcloud beta container clusters upgrade

```text
NAME
    gcloud beta container clusters upgrade - upgrade the Kubernetes version of
        an existing container cluster

SYNOPSIS
    gcloud beta container clusters upgrade NAME [--async]
        [--cluster-version=CLUSTER_VERSION]
        [--control-plane-soak-duration=CONTROL_PLANE_SOAK_DURATION]
        [--image=IMAGE] [--image-project=IMAGE_PROJECT]
        [--image-type=IMAGE_TYPE] [--master] [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container clusters upgrade

```text
NAME
    gcloud alpha container clusters upgrade - upgrade the Kubernetes version of
        an existing container cluster

SYNOPSIS
    gcloud alpha container clusters upgrade NAME [--async]
        [--cluster-version=CLUSTER_VERSION]
        [--control-plane-soak-duration=CONTROL_PLANE_SOAK_DURATION]
        [--image=IMAGE] [--image-project=IMAGE_PROJECT]
        [--image-type=IMAGE_TYPE] [--master] [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [--security-profile=SECURITY_PROFILE --security-profile-runtime-rules]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container clusters upgrade` | `NAME` | POSITIONAL ARGUMENTS | The name of the cluster to upgrade. |
| `gcloud container clusters upgrade` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container clusters upgrade` | `--cluster-version=CLUSTER_VERSION` | FLAGS | The GKE release version to which to upgrade the cluster's node pools or master. |
| `gcloud container clusters upgrade` | `--control-plane-soak-duration=CONTROL_PLANE_SOAK_DURATION` | FLAGS | The soak duration for the rollback-able control plane upgrade. |
| `gcloud container clusters upgrade` | `--image=IMAGE` | FLAGS | The Operating System image for the node pool. |
| `gcloud container clusters upgrade` | `--image-project=IMAGE_PROJECT` | FLAGS | The Google Cloud project storing the Operating System image for the node pool. |
| `gcloud container clusters upgrade` | `--image-type=IMAGE_TYPE` | FLAGS | The image type to use for the cluster/node pool. |
| `gcloud container clusters upgrade` | `--master` | FLAGS | Upgrade the cluster's master. |
| `gcloud container clusters upgrade` | `--node-pool=NODE_POOL` | FLAGS | The node pool to upgrade. |
| `gcloud container clusters upgrade` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container clusters upgrade` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container clusters upgrade` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
