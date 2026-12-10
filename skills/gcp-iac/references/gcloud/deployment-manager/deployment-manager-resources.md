---
source: https://docs.cloud.google.com/sdk/gcloud/reference/deployment-manager/resources
---

# gcloud deployment-manager resources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud deployment-manager resources describe

```text
NAME
    gcloud deployment-manager resources describe - provide information about a
        resource

SYNOPSIS
    gcloud deployment-manager resources describe RESOURCE
        [--deployment=DEPLOYMENT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command prints out all available details about a resource.

EXAMPLES
    To display information about a resource, run:

        $ gcloud deployment-manager resources describe \
            --deployment=my-deployment my-resource-name

POSITIONAL ARGUMENTS
     RESOURCE
        Resource name.

FLAGS
     --deployment=DEPLOYMENT
        Deployment name

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha deployment-manager resources describe

        $ gcloud beta deployment-manager resources describe
```

### gcloud deployment-manager resources list

```text
NAME
    gcloud deployment-manager resources list - list resources in a deployment

SYNOPSIS
    gcloud deployment-manager resources list [--deployment=DEPLOYMENT]
        [--simple-list] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Prints a table with summary information on all resources in the deployment.

EXAMPLES
    To print out a list of resources in the deployment with some summary
    information about each, run:

        $ gcloud deployment-manager resources list --deployment=my-deployment

    To print only the name of each resource, run:

        $ gcloud deployment-manager resources list \
            --deployment=my-deployment --simple-list

FLAGS
     --deployment=DEPLOYMENT
        Deployment name

     --simple-list
        Changes the --format flag to print the resource IDs. Otherwise either
        the --format value or the default format is used.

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

        $ gcloud alpha deployment-manager resources list

        $ gcloud beta deployment-manager resources list
```

### gcloud beta deployment-manager resources describe

```text
NAME
    gcloud beta deployment-manager resources describe - provide information
        about a resource

SYNOPSIS
    gcloud beta deployment-manager resources describe RESOURCE
        [--deployment=DEPLOYMENT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta deployment-manager resources list

```text
NAME
    gcloud beta deployment-manager resources list - list resources in a
        deployment

SYNOPSIS
    gcloud beta deployment-manager resources list [--deployment=DEPLOYMENT]
        [--simple-list] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager resources describe

```text
NAME
    gcloud alpha deployment-manager resources describe - provide information
        about a resource

SYNOPSIS
    gcloud alpha deployment-manager resources describe RESOURCE
        [--deployment=DEPLOYMENT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager resources list

```text
NAME
    gcloud alpha deployment-manager resources list - list resources in a
        deployment

SYNOPSIS
    gcloud alpha deployment-manager resources list [--deployment=DEPLOYMENT]
        [--simple-list] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud deployment-manager resources describe` | `RESOURCE` | POSITIONAL ARGUMENTS | Resource name. |
| `gcloud deployment-manager resources describe` | `--deployment=DEPLOYMENT` | FLAGS | Deployment name |
| `gcloud deployment-manager resources list` | `--deployment=DEPLOYMENT` | FLAGS | Deployment name |
| `gcloud deployment-manager resources list` | `--simple-list` | FLAGS | Changes the --format flag to print the resource IDs. |
| `gcloud deployment-manager resources list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud deployment-manager resources list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud deployment-manager resources list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud deployment-manager resources list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud deployment-manager resources list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated: the Deployment Manager documentation says "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.", "After June 30, 2027, you won't be able to use the Deployment Manager service, and it will be turned down. All related APIs and functions will no longer be supported." and "As of June 30, 2026, new users are blocked from enabling Google Cloud Deployment Manager V2 API or creating their first deployment."; it recommends Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-19).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/deployment-manager/resources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
