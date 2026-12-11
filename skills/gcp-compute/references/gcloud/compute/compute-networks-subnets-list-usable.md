---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/list-usable
---

# gcloud compute networks subnets list-usable

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute networks subnets list-usable

```text
NAME
    gcloud compute networks subnets list-usable - list Compute Engine
        subnetworks permitted for use

SYNOPSIS
    gcloud compute networks subnets list-usable
        [--service-project=SERVICE_PROJECT] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute networks subnets list-usable is used to list Compute Engine
    subnetworks in a project that the user has permission to use.

    By default, usable subnetworks are listed for the default Google Cloud
    project and user account. These values can be overridden by setting the
    global flags: --project=PROJECT_ID and/or --account=ACCOUNT.

EXAMPLES
    To list all subnetworks in the default project that are usable by the
    default user:

        $ gcloud compute networks subnets list-usable

    To list all subnetworks in the host project HOST_PROJECT_ID of Shared VPC
    that are usable in the service project SERVICE_PROJECT_ID (see Shared VPC
    documentation (https://cloud.google.com/vpc/docs/shared-vpc/)) by the
    default user:

        $ gcloud compute networks subnets list-usable \
            --project=HOST_PROJECT_ID --service-project=SERVICE_PROJECT_ID

    To list all subnetworks in the project PROJECT_ID that are usable by the
    user ACCOUNT:

        $ gcloud compute networks subnets list-usable --project=PROJECT_ID \
            --account=ACCOUNT

FLAGS
     --service-project=SERVICE_PROJECT
        The project id or project number in which the subnetwork is intended to
        be used. Only applied for Shared VPC. See Shared VPC documentation
        (https://cloud.google.com/vpc/docs/shared-vpc/).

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

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute networks subnets list-usable

        $ gcloud beta compute networks subnets list-usable
```

### gcloud beta compute networks subnets list-usable

```text
NAME
    gcloud beta compute networks subnets list-usable - list Compute Engine
        subnetworks permitted for use

SYNOPSIS
    gcloud beta compute networks subnets list-usable
        [--service-project=SERVICE_PROJECT] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute networks subnets list-usable

```text
NAME
    gcloud alpha compute networks subnets list-usable - list Compute Engine
        subnetworks permitted for use

SYNOPSIS
    gcloud alpha compute networks subnets list-usable
        [--service-project=SERVICE_PROJECT] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute networks subnets list-usable` | `--service-project=SERVICE_PROJECT` | FLAGS | The project id or project number in which the subnetwork is intended to be used. |
| `gcloud compute networks subnets list-usable` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute networks subnets list-usable` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute networks subnets list-usable` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute networks subnets list-usable` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute networks subnets list-usable` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/networks/subnets/list-usable (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
