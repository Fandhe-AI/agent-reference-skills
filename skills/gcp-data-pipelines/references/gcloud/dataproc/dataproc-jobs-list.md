---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/list
---

# gcloud dataproc jobs list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc jobs list

```text
NAME
    gcloud dataproc jobs list - list jobs in a project

SYNOPSIS
    gcloud dataproc jobs list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List jobs in a project. An optional filter can be used to constrain the
    jobs returned. Filters are case-sensitive and have the following syntax:

        [field = value] AND [field [= value]] ...

    where field is status.state or labels.[KEY], and [KEY] is a label key.
    value can be * to match all values. status.state can be either ACTIVE or
    INACTIVE. Only the logical AND operator is supported; space-separated items
    are treated as having an implicit AND operator.

EXAMPLES
    To see the list of all jobs in Dataproc's 'us-central1' region, run:

        $ gcloud dataproc jobs list --region=us-central1

    To see a list of all active jobs in cluster 'mycluster' with a label
    env=staging located in 'us-central1', run:

        $ gcloud dataproc jobs list --region=us-central1 \
            --filter='status.state = ACTIVE AND
            placement.clusterName = 'mycluster' AND labels.env = staging'

FLAGS
     --cluster=CLUSTER
        Restrict to the jobs of this Dataproc cluster.

     --region=REGION
        Dataproc region to use. Each Dataproc region constitutes an independent
        resource namespace constrained to deploying instances into Compute
        Engine zones inside the region. Overrides the default dataproc/region
        property value for this command invocation.

     --state-filter=STATE_FILTER
        Filter by job state. STATE_FILTER must be one of: active, inactive.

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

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

        $ gcloud alpha dataproc jobs list

        $ gcloud beta dataproc jobs list
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined, and the nested single quotes around `mycluster` are changed to double quotes so the shell does not end the quoted filter.

```bash
gcloud dataproc jobs list \
    --region=us-central1 \
    --filter='status.state = ACTIVE AND placement.clusterName = "mycluster" AND labels.env = staging'
```

### gcloud beta dataproc jobs list

```text
NAME
    gcloud beta dataproc jobs list - list jobs in a project

SYNOPSIS
    gcloud beta dataproc jobs list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc jobs list

```text
NAME
    gcloud alpha dataproc jobs list - list jobs in a project

SYNOPSIS
    gcloud alpha dataproc jobs list [--cluster=CLUSTER] [--region=REGION]
        [--state-filter=STATE_FILTER] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc jobs list` | `--cluster=CLUSTER` | FLAGS | Restrict to the jobs of this Dataproc cluster. |
| `gcloud dataproc jobs list` | `--region=REGION` | FLAGS | Dataproc region to use. |
| `gcloud dataproc jobs list` | `--state-filter=STATE_FILTER` | FLAGS | Filter by job state. |
| `gcloud dataproc jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataproc jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataproc jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud dataproc jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Adapted from the official docs: the nested single quotes around `mycluster` in the `--filter` example are changed to double quotes (`placement.clusterName = "mycluster"`) so the single-quoted filter is not split by the shell.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/jobs/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
