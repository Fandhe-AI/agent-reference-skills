---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/node-pools/rollback
---

# gcloud container node-pools rollback

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container node-pools rollback

Adapted (not in the official docs): in this help text, the `rollback` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container node-pools rollback - rollback a node-pool upgrade

SYNOPSIS
    gcloud container node-pools rollback NAME [--async] [--cluster=CLUSTER]
        [--respect-pdb=RESPECT_PDB]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Rollback a node-pool upgrade.

    Rollback is a method used after a canceled or failed node-pool upgrade. It
    makes a best-effort attempt to revert the pool back to its original state.

EXAMPLES
    To roll back a canceled or failed upgrade in "node-pool-1" in the cluster
    "sample-cluster", run:

        $ gcloud container node-pools rollback node-pool-1 \
            --cluster=sample-cluster \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        The name of the node pool to rollback.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cluster=CLUSTER
        The cluster from which to rollback the node pool. Overrides the default
        container/cluster property value for this command invocation.

     --respect-pdb=RESPECT_PDB
        Indicates whether node pool rollbacks should respect pod disruption
        budgets.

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

        $ gcloud alpha container node-pools rollback

        $ gcloud beta container node-pools rollback
```

### gcloud beta container node-pools rollback

```text
NAME
    gcloud beta container node-pools rollback - rollback a node-pool upgrade

SYNOPSIS
    gcloud beta container node-pools rollback NAME [--async]
        [--cluster=CLUSTER] [--respect-pdb=RESPECT_PDB]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container node-pools rollback

```text
NAME
    gcloud alpha container node-pools rollback - rollback a node-pool upgrade

SYNOPSIS
    gcloud alpha container node-pools rollback NAME [--async]
        [--cluster=CLUSTER] [--respect-pdb=RESPECT_PDB]
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container node-pools rollback` | `NAME` | POSITIONAL ARGUMENTS | The name of the node pool to rollback. |
| `gcloud container node-pools rollback` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container node-pools rollback` | `--cluster=CLUSTER` | FLAGS | The cluster from which to rollback the node pool. |
| `gcloud container node-pools rollback` | `--respect-pdb=RESPECT_PDB` | FLAGS | Indicates whether node pool rollbacks should respect pod disruption budgets. |
| `gcloud container node-pools rollback` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container node-pools rollback` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container node-pools rollback` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `rollback` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/node-pools/rollback (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
