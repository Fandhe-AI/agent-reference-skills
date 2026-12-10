---
source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/hot-tablets
---

# gcloud bigtable hot-tablets

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud bigtable hot-tablets list

```text
NAME
    gcloud bigtable hot-tablets list - list hot tablets in a Cloud Bigtable
        cluster

SYNOPSIS
    gcloud bigtable hot-tablets list (CLUSTER : --instance=INSTANCE)
        [--end-time=END_TIME] [--start-time=START_TIME] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List hot tablets in a Cloud Bigtable cluster.

EXAMPLES
    Search for hot tablets in the past 24 hours:

        $ gcloud bigtable hot-tablets list my-cluster-id \
            --instance=my-instance-id

    Search for hot tablets with start and end times by minute:

        $ gcloud bigtable hot-tablets list my-cluster-id \
            --instance=my-instance-id --start-time="2018-08-12 03:30:00" \
            --end-time="2018-08-13 17:00:00"

    Search for hot tablets with start and end times by day:

        $ gcloud bigtable hot-tablets list my-cluster-id \
            --instance=my-instance-id --start-time=2018-01-01 \
            --end-time=2018-01-05

POSITIONAL ARGUMENTS
     Cluster resource - The cluster to list hot tablets for. The arguments in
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

       --instance=INSTANCE
          Bigtable instance for the cluster.

          To set the instance attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --instance on the command line.

FLAGS
     --end-time=END_TIME
        End time of the time range to search for hot tablets. See $ gcloud
        topic datetimes for information on time formats.

     --start-time=START_TIME
        Start time of the time range to search for hot tablets. See $ gcloud
        topic datetimes for information on time formats.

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

        $ gcloud alpha bigtable hot-tablets list

        $ gcloud beta bigtable hot-tablets list
```

### gcloud beta bigtable hot-tablets list

```text
NAME
    gcloud beta bigtable hot-tablets list - list hot tablets in a Cloud
        Bigtable cluster

SYNOPSIS
    gcloud beta bigtable hot-tablets list (CLUSTER : --instance=INSTANCE)
        [--end-time=END_TIME] [--start-time=START_TIME] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha bigtable hot-tablets list

```text
NAME
    gcloud alpha bigtable hot-tablets list - list hot tablets in a Cloud
        Bigtable cluster

SYNOPSIS
    gcloud alpha bigtable hot-tablets list (CLUSTER : --instance=INSTANCE)
        [--end-time=END_TIME] [--start-time=START_TIME] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud bigtable hot-tablets list` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud bigtable hot-tablets list` | `--instance=INSTANCE` | POSITIONAL ARGUMENTS | Bigtable instance for the cluster. |
| `gcloud bigtable hot-tablets list` | `--end-time=END_TIME` | FLAGS | End time of the time range to search for hot tablets. |
| `gcloud bigtable hot-tablets list` | `--start-time=START_TIME` | FLAGS | Start time of the time range to search for hot tablets. |
| `gcloud bigtable hot-tablets list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud bigtable hot-tablets list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud bigtable hot-tablets list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud bigtable hot-tablets list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud bigtable hot-tablets list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/bigtable/hot-tablets (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
