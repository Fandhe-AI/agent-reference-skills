---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/resize
---

# gcloud container clusters resize

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container clusters resize

Adapted (not in the official docs): in this help text, the `resize` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container clusters resize - resizes an existing cluster for running
        containers

SYNOPSIS
    gcloud container clusters resize NAME
        (--num-nodes=NUM_NODES | --size=NUM_NODES) [--async]
        [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Resize an existing cluster to a provided size.

    If you have multiple node pools, you must specify which node pool to resize
    by using the --node-pool flag. You are not required to use the flag if you
    have a single node pool.

    When increasing the size of a container cluster, the new instances are
    created with the same configuration as the existing instances. Existing
    pods are not moved onto the new instances, but new pods (such as those
    created by resizing a replication controller) will be scheduled onto the
    new instances.

    When decreasing a cluster, the nodes are drained. As a result, the pods
    running on these nodes are gracefully terminated. If your pods are being
    managed by a workload controller, the controller will attempt to reschedule
    them onto the remaining instances. If your pods are not managed by a
    workload controller, they will not be restarted. Note that when resizing
    down, instances running pods and instances without pods are not
    differentiated. Resize will pick instances to remove at random.

    When you resize a node pool that spans multiple zones, the new size
    represents the number of nodes in the node pool per zone. For example, if
    you have a node pool of size 2 spanning two zones, the total node count is
    4. If you resize the node pool with --num-nodes=4, the total node count
    becomes 8.

EXAMPLES
    To resize the default node pool of an existing cluster, run:

        $ gcloud container clusters resize sample-cluster --num-nodes=2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of this cluster.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --num-nodes=NUM_NODES
          Target number of nodes in the cluster.

       --size=NUM_NODES
          (DEPRECATED) Target number of nodes in the cluster.

          The --size flag is now deprecated. Please use --num-nodes instead.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --node-pool=NODE_POOL
        The node pool to resize.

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

        $ gcloud alpha container clusters resize

        $ gcloud beta container clusters resize
```

### gcloud beta container clusters resize

```text
NAME
    gcloud beta container clusters resize - resizes an existing cluster for
        running containers

SYNOPSIS
    gcloud beta container clusters resize NAME
        (--num-nodes=NUM_NODES | --size=NUM_NODES) [--async]
        [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container clusters resize

```text
NAME
    gcloud alpha container clusters resize - resizes an existing cluster for
        running containers

SYNOPSIS
    gcloud alpha container clusters resize NAME
        (--num-nodes=NUM_NODES | --size=NUM_NODES) [--async]
        [--node-pool=NODE_POOL]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container clusters resize` | `NAME` | POSITIONAL ARGUMENTS | The name of this cluster. |
| `gcloud container clusters resize` | `--num-nodes=NUM_NODES` | REQUIRED FLAGS | Target number of nodes in the cluster. |
| `gcloud container clusters resize` | `--size=NUM_NODES` | REQUIRED FLAGS | (DEPRECATED) Target number of nodes in the cluster. |
| `gcloud container clusters resize` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container clusters resize` | `--node-pool=NODE_POOL` | OPTIONAL FLAGS | The node pool to resize. |
| `gcloud container clusters resize` | `--location=LOCATION` | OPTIONAL FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container clusters resize` | `--region=REGION` | OPTIONAL FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container clusters resize` | `--zone=ZONE, -z ZONE` | OPTIONAL FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `resize` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud container clusters resize --size`: "The --size flag is now deprecated. Please use --num-nodes instead.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/resize (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
