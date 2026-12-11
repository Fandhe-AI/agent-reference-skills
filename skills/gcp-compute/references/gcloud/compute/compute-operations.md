---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/operations
---

# gcloud compute operations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute operations describe

```text
NAME
    gcloud compute operations describe - describe a Compute Engine operation

SYNOPSIS
    gcloud compute operations describe NAME
        [--global | --region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute operations describe displays all data associated with a
    Compute Engine operation in a project.

EXAMPLES
    To get details about a global operation (e.g. operation-111-222-333-444),
    run:

        $ gcloud compute operations describe operation-111-222-333-444 \
            --global

    To get details about a regional operation, run:

        $ gcloud compute operations describe operation-111-222-333-444 \
            --region=us-central1

    To get details about a zonal operation, run:

        $ gcloud compute operations describe operation-111-222-333-444 \
            --zone=us-central1-a

POSITIONAL ARGUMENTS
     NAME
        Name of the operation returned by an asynchronous command. Use gcloud
        compute operations list to display recent operations.

FLAGS
     At most one of these can be specified:

       --global
          If set, the operation is global.

       --region=REGION
          Region of the operation to describe. Overrides the default
          compute/region property value for this command invocation.

       --zone=ZONE
          Zone of the operation to describe. Overrides the default compute/zone
          property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute operations describe

        $ gcloud beta compute operations describe
```

### gcloud compute operations list

```text
NAME
    gcloud compute operations list - list Google Compute Engine operations

SYNOPSIS
    gcloud compute operations list [NAME ...] [--regexp=REGEXP, -r REGEXP]
        [--global | --regions=[REGION,...] | --zones=[ZONE,...]]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute operations list displays all Google Compute Engine
    operations in a project.

    By default, global operations and operations from all regions are listed.
    The results can be narrowed down by providing the --global or --regions
    flag.

EXAMPLES
    To list all operations in a project in table form, run:

        $ gcloud compute operations list

    To list the URIs of all operations in a project, run:

        $ gcloud compute operations list --uri

    To list all global operations in a project, run:

        $ gcloud compute operations list --global

    To list all operations in the us-central1 and europe-west1 regions, given
    they are regional resources, run:

        $ gcloud compute operations list \
            --filter="region:( europe-west1 us-central1 )"

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     At most one of these can be specified:

       --global
          If provided, only global resources are shown.

       --regions=[REGION,...]
          If provided, only regional resources are shown. If arguments are
          provided, only resources from the given regions are shown.

       --zones=[ZONE,...]
          If provided, only zonal resources are shown. If arguments are
          provided, only resources from the given zones are shown.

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

        $ gcloud alpha compute operations list

        $ gcloud beta compute operations list
```

### gcloud beta compute operations describe

```text
NAME
    gcloud beta compute operations describe - describe a Compute Engine
        operation

SYNOPSIS
    gcloud beta compute operations describe NAME
        [--global | --region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute operations list

```text
NAME
    gcloud beta compute operations list - list Compute Engine operations

SYNOPSIS
    gcloud beta compute operations list [NAME ...] [--global]
        [--regexp=REGEXP, -r REGEXP] [--regions=[REGION,...]]
        [--zones=[ZONE,...]] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute operations describe

```text
NAME
    gcloud alpha compute operations describe - describe a Compute Engine
        operation

SYNOPSIS
    gcloud alpha compute operations describe NAME
        [--folder=FOLDER | --organization=ORGANIZATION]
        [--global | --region=REGION | --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute operations list

```text
NAME
    gcloud alpha compute operations list - list Compute Engine operations

SYNOPSIS
    gcloud alpha compute operations list [NAME ...] [--global]
        [--regexp=REGEXP, -r REGEXP] [--regions=[REGION,...]]
        [--zones=[ZONE,...]] [--folder=FOLDER | --organization=ORGANIZATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute operations describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the operation returned by an asynchronous command. |
| `gcloud compute operations describe` | `--global` | FLAGS | If set, the operation is global. |
| `gcloud compute operations describe` | `--region=REGION` | FLAGS | Region of the operation to describe. |
| `gcloud compute operations describe` | `--zone=ZONE` | FLAGS | Zone of the operation to describe. |
| `gcloud compute operations list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute operations list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute operations list` | `--global` | FLAGS | If provided, only global resources are shown. |
| `gcloud compute operations list` | `--regions=[REGION,...]` | FLAGS | If provided, only regional resources are shown. |
| `gcloud compute operations list` | `--zones=[ZONE,...]` | FLAGS | If provided, only zonal resources are shown. |
| `gcloud compute operations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute operations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute operations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute operations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute operations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute operations list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute operations list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/operations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
