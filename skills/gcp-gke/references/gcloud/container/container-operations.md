---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/operations
---

# gcloud container operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container operations cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container operations cancel - cancel a running operation

SYNOPSIS
    gcloud container operations cancel OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancel a running operation.

    Cancel is a best-effort method for aborting a running operation. Operations
    that have already completed can not be cancelled. If the operation has
    passed the "point of no-return", cancel will have no effect.

    An example of "point of no-return" in the context of Upgrade operations
    would be if all the nodes have been upgraded but the operation hasn't been
    marked as complete.

    Only node pool upgrade operations support cancellation.

EXAMPLES
    To cancel an operation, run:

        $ gcloud container operations cancel sample-operation-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION_ID
        The operation id to cancel.

FLAGS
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

        $ gcloud alpha container operations cancel

        $ gcloud beta container operations cancel
```

### gcloud container operations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container operations describe - describe an operation

SYNOPSIS
    gcloud container operations describe OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an operation.

EXAMPLES
    To describe an operation, run:

        $ gcloud container operations describe sample-operation-id \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     OPERATION_ID
        The operation id to look up.

FLAGS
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

        $ gcloud alpha container operations describe

        $ gcloud beta container operations describe
```

### gcloud container operations list

```text
NAME
    gcloud container operations list - list operations for container clusters

SYNOPSIS
    gcloud container operations list
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List operations for container clusters.

EXAMPLES
    To list operations, run:

        $ gcloud container operations list

FLAGS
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

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container operations list

        $ gcloud beta container operations list
```

### gcloud container operations wait

```text
NAME
    gcloud container operations wait - poll an operation for completion

SYNOPSIS
    gcloud container operations wait OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Poll an operation for completion.

EXAMPLES
    To poll an operation for completion, run:

        $ gcloud container operations wait sample-operation-id

POSITIONAL ARGUMENTS
     OPERATION_ID
        The operation id to poll.

FLAGS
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

        $ gcloud alpha container operations wait

        $ gcloud beta container operations wait
```

### gcloud beta container operations cancel

```text
NAME
    gcloud beta container operations cancel - cancel a running operation

SYNOPSIS
    gcloud beta container operations cancel OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container operations describe

```text
NAME
    gcloud beta container operations describe - describe an operation

SYNOPSIS
    gcloud beta container operations describe OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container operations list

```text
NAME
    gcloud beta container operations list - list operations for container
        clusters

SYNOPSIS
    gcloud beta container operations list
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container operations wait

```text
NAME
    gcloud beta container operations wait - poll an operation for completion

SYNOPSIS
    gcloud beta container operations wait OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container operations cancel

```text
NAME
    gcloud alpha container operations cancel - cancel a running operation

SYNOPSIS
    gcloud alpha container operations cancel OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container operations describe

```text
NAME
    gcloud alpha container operations describe - describe an operation

SYNOPSIS
    gcloud alpha container operations describe OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container operations list

```text
NAME
    gcloud alpha container operations list - list operations for container
        clusters

SYNOPSIS
    gcloud alpha container operations list
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container operations wait

```text
NAME
    gcloud alpha container operations wait - poll an operation for completion

SYNOPSIS
    gcloud alpha container operations wait OPERATION_ID
        [--location=LOCATION | --region=REGION | --zone=ZONE, -z ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container operations cancel` | `OPERATION_ID` | POSITIONAL ARGUMENTS | The operation id to cancel. |
| `gcloud container operations cancel` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container operations cancel` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container operations cancel` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |
| `gcloud container operations describe` | `OPERATION_ID` | POSITIONAL ARGUMENTS | The operation id to look up. |
| `gcloud container operations describe` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container operations describe` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container operations describe` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |
| `gcloud container operations list` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container operations list` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container operations list` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |
| `gcloud container operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud container operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud container operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud container operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud container operations wait` | `OPERATION_ID` | POSITIONAL ARGUMENTS | The operation id to poll. |
| `gcloud container operations wait` | `--location=LOCATION` | FLAGS | Compute zone or region (e.g. us-central1-a or us-central1) for the cluster. |
| `gcloud container operations wait` | `--region=REGION` | FLAGS | Compute region (e.g. us-central1) for a regional cluster. |
| `gcloud container operations wait` | `--zone=ZONE, -z ZONE` | FLAGS | Compute zone (e.g. us-central1-a) for a zonal cluster. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
